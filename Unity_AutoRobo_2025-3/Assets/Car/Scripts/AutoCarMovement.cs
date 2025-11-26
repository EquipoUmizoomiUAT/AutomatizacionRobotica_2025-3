using UnityEngine;
using TMPro;
using UnityEngine.UIElements;

public class AutoCarMovement : MonoBehaviour
{
    public float moveSpeed = 10f; 
    public float turnSpeed = 60f; 

    public LayerMask trackLayer;

    public float sensorLength = 1f;

    public Transform sensorLeft;
    public Transform sensorRight;



    void Update()
    {
        Vector3 leftRayDir = (-transform.up - transform.right * 1f).normalized;
        Vector3 rightRayDir = (-transform.up + transform.right * 1f).normalized;


        bool isLeftOnTrack = Physics.Raycast(
        sensorLeft.position,
        leftRayDir,
        sensorLength,
        trackLayer        
        );

        bool isRightOnTrack = Physics.Raycast(
            sensorRight.position,
            rightRayDir, 
            sensorLength,
            trackLayer
        );

        Debug.Log($"Izquierda {isLeftOnTrack} | Derecha {isRightOnTrack}");

        if (!isLeftOnTrack && isRightOnTrack)
        {
            transform.Rotate(Vector3.up, turnSpeed * Time.deltaTime);
            Debug.Log("Derecha");
        }
        else if (isLeftOnTrack && !isRightOnTrack)
        {
            transform.Rotate(Vector3.up, -turnSpeed * Time.deltaTime);
            Debug.Log("Izquierda");
        }

        transform.Translate(Vector3.forward * moveSpeed * Time.deltaTime, Space.Self);
    }
    void OnDrawGizmos()
    {
        if (sensorLeft == null || sensorRight == null || !Application.isPlaying) return;

        Vector3 leftRayDir = (-transform.up - transform.right * 1f).normalized;
        Vector3 rightRayDir = (-transform.up + transform.right * 1f).normalized;

        Vector3 leftOrigin = sensorLeft.position;
        Vector3 leftEnd = leftOrigin + (leftRayDir * sensorLength);

        Gizmos.color = Color.red;
        Gizmos.DrawLine(leftOrigin, leftEnd);
        Gizmos.DrawSphere(leftEnd, 0.1f);

        Vector3 rightOrigin = sensorRight.position;
        Vector3 rightEnd = rightOrigin + (rightRayDir * sensorLength);

        Gizmos.color = Color.blue;
        Gizmos.DrawLine(rightOrigin, rightEnd);
        Gizmos.DrawSphere(rightEnd, 0.1f);
    }
}