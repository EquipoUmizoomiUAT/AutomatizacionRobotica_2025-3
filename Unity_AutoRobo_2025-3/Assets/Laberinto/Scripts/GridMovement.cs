using UnityEngine;

public class GridMovement : MonoBehaviour
{
    public float moveSpeed = 5f;
    private Vector3 targetPosition;
    private bool isMoving = false;
    private float gridSize = 1f; // Debe coincidir con cellSize del generador

    void Start()
    {
        // Ajustar posición inicial a la grilla
        targetPosition = transform.position;
    }

    void Update()
    {
        // Solo procesar input si ya terminamos de movernos
        if (!isMoving)
        {
            if (Input.GetKey(KeyCode.W)) AttemptMove(Vector3.forward);
            else if (Input.GetKey(KeyCode.S)) AttemptMove(Vector3.back);
            else if (Input.GetKey(KeyCode.A)) AttemptMove(Vector3.left);
            else if (Input.GetKey(KeyCode.D)) AttemptMove(Vector3.right);
        }
        else
        {
            MoveSmoothly();
        }
    }

    void AttemptMove(Vector3 direction)
    {
        Vector3 intendedPos = transform.position + (direction * gridSize);
        
        // Opción A: Usar la matriz del generador (más preciso según tu punto 2)
        int gridX = Mathf.RoundToInt(intendedPos.x / gridSize);
        int gridY = Mathf.RoundToInt(intendedPos.z / gridSize);

        if (MazeGenerator.Instance != null)
        {
            if (!MazeGenerator.Instance.IsWall(gridX, gridY))
            {
                targetPosition = intendedPos;
                isMoving = true;
            }
        }
        // Opción B: Si no quisieras usar la matriz, usarías Physics.Raycast aquí.
    }

    void MoveSmoothly()
    {
        transform.position = Vector3.MoveTowards(transform.position, targetPosition, moveSpeed * Time.deltaTime);
        if (Vector3.Distance(transform.position, targetPosition) < 0.01f)
        {
            transform.position = targetPosition;
            isMoving = false;
        }
    }
}