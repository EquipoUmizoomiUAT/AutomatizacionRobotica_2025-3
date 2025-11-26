using UnityEngine;
using TMPro;
using UnityEngine.UIElements;

public class Obstaculos : MonoBehaviour
{
    public float moveSpeed = 10f;
    public float turnSpeed = 60f;

    public LayerMask trackLayer;
    public float sensorLength = 1f;
    public Transform sensorLeft;
    public Transform sensorRight;

    public LayerMask obstacleLayer; 
    public float obstacleSensorLength = 3f; 
    public Transform sensorFront;
 

    void Update()
    {
        

        bool isObstacleCenter = Physics.Raycast(
            sensorFront.position,
            sensorFront.forward, 
            obstacleSensorLength,
            obstacleLayer
        );

        bool isObstacleLeft = Physics.Raycast(
            sensorLeft.position,
            sensorLeft.forward, 
            obstacleSensorLength,
            obstacleLayer
        );

        bool isObstacleRight = Physics.Raycast(
            sensorRight.position,
            sensorRight.forward, 
            obstacleSensorLength,
            obstacleLayer
        );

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

        if (isObstacleCenter || isObstacleLeft || isObstacleRight)
        {
            if (isObstacleLeft && !isObstacleRight)
            {
                transform.Rotate(Vector3.up, turnSpeed * Time.deltaTime);
            }
            else if (!isObstacleLeft && isObstacleRight)
            {
                transform.Rotate(Vector3.up, -turnSpeed * Time.deltaTime);
            }
            else
            {
                transform.Rotate(Vector3.up, turnSpeed * Time.deltaTime);
            }
        }
        else if (!isLeftOnTrack && isRightOnTrack)
        {
            transform.Rotate(Vector3.up, turnSpeed * Time.deltaTime);
        }
        else if (isLeftOnTrack && !isRightOnTrack)
        {
            transform.Rotate(Vector3.up, -turnSpeed * Time.deltaTime);
        }
        transform.Translate(Vector3.forward * moveSpeed * Time.deltaTime, Space.Self);
    }

    void OnDrawGizmos()
    {
        if (sensorLeft != null && sensorRight != null && Application.isPlaying)
        {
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

        if (sensorFront != null && sensorLeft != null && sensorRight != null && Application.isPlaying)
        {
            Gizmos.color = Color.yellow; 

            Vector3 centerOrigin = sensorFront.position;
            Vector3 centerEnd = centerOrigin + (sensorFront.forward * obstacleSensorLength);
            Gizmos.DrawLine(centerOrigin, centerEnd);
            Gizmos.DrawSphere(centerEnd, 0.1f);

            Vector3 leftOrigin = sensorLeft.position;
            Vector3 leftEnd = leftOrigin + (sensorLeft.forward * obstacleSensorLength);
            Gizmos.DrawLine(leftOrigin, leftEnd);
            Gizmos.DrawSphere(leftEnd, 0.1f);

            Vector3 rightOrigin = sensorRight.position;
            Vector3 rightEnd = rightOrigin + (sensorRight.forward * obstacleSensorLength);
            Gizmos.DrawLine(rightOrigin, rightEnd);
            Gizmos.DrawSphere(rightEnd, 0.1f);
        }
    }
}