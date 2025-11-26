using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class BlindSolver : MonoBehaviour
{
    public float stepDelay = 0.2f;
    public float gridSize = 1f;
    public LayerMask wallLayer; // Asignar capa "Muros"

    private Vector3 targetPosition;
    private HashSet<Vector2Int> visitedCells = new HashSet<Vector2Int>();
    private Stack<Vector3> pathStack = new Stack<Vector3>();
    private bool isSolved = false;

    void Start()
    {
        targetPosition = transform.position;
        VisitCell(transform.position);
        pathStack.Push(transform.position);
        StartCoroutine(SolveMaze());
    }

    IEnumerator SolveMaze()
    {
        yield return new WaitForSeconds(1f);

        while (!isSolved)
        {
            // 1. Movimiento visual
            while (Vector3.Distance(transform.position, targetPosition) > 0.01f)
            {
                transform.position = Vector3.MoveTowards(transform.position, targetPosition, 10f * Time.deltaTime);
                yield return null;
            }
            transform.position = targetPosition;

            // 2. Verificar Victoria
            Collider[] hits = Physics.OverlapSphere(transform.position, 0.2f);
            foreach(var hit in hits)
            {
                if (hit.CompareTag("Finish"))
                {
                    Debug.Log("¡Salida Encontrada!");
                    isSolved = true;
                    yield break;
                }
            }

            // 3. Escanear entorno
            Vector3 nextMove = Vector3.zero;
            bool foundNewPath = false;
            Vector3[] directions = { Vector3.forward, Vector3.right, Vector3.back, Vector3.left };
            Shuffle(directions);

            foreach (Vector3 dir in directions)
            {
                Vector3 checkPos = transform.position + (dir * gridSize);

                // CHECK A: ¿Hay muro? (Usando LayerMask)
                bool hitWall = Physics.CheckSphere(checkPos, 0.2f, wallLayer);

                // CHECK B: ¿Hay piso debajo? (Evitar el vacío)
                // Lanzamos un rayo desde un poco arriba hacia abajo
                bool hasFloor = Physics.Raycast(checkPos + Vector3.up, Vector3.down, 2f);

                // Condición para moverse: No hay muro Y Sí hay piso
                if (!hitWall && hasFloor)
                {
                    if (!IsVisited(checkPos))
                    {
                        nextMove = checkPos;
                        foundNewPath = true;
                        break;
                    }
                }
            }

            if (foundNewPath)
            {
                VisitCell(nextMove);
                pathStack.Push(transform.position);
                targetPosition = nextMove;
            }
            else
            {
                // Backtracking
                if (pathStack.Count > 0)
                {
                    targetPosition = pathStack.Pop();
                }
                else
                {
                    Debug.Log("Atascado o sin solución.");
                    yield break;
                }
            }
            yield return new WaitForSeconds(stepDelay);
        }
    }

    void VisitCell(Vector3 worldPos)
    {
        Vector2Int coord = new Vector2Int(Mathf.RoundToInt(worldPos.x), Mathf.RoundToInt(worldPos.z));
        visitedCells.Add(coord);
    }

    bool IsVisited(Vector3 worldPos)
    {
        Vector2Int coord = new Vector2Int(Mathf.RoundToInt(worldPos.x), Mathf.RoundToInt(worldPos.z));
        return visitedCells.Contains(coord);
    }

    void Shuffle(Vector3[] array)
    {
        for (int i = 0; i < array.Length; i++)
        {
            Vector3 temp = array[i];
            int randomIndex = Random.Range(i, array.Length);
            array[i] = array[randomIndex];
            array[randomIndex] = temp;
        }
    }
    
    // Debug visual
    void OnDrawGizmos()
    {
        Gizmos.color = Color.yellow;
        Gizmos.DrawLine(transform.position, transform.position + Vector3.down * 1.5f);
    }
}