using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class MazeGenerator : MonoBehaviour
{
    [Header("Configuración")]
    public int width = 21; 
    public int height = 21;
    public float cellSize = 1f;

    [Header("Prefabs")]
    public GameObject wallPrefab;
    public GameObject floorPrefab;
    public GameObject startPrefab; 
    public GameObject endPrefab;   
    public GameObject playerPrefab;

    private int[,] mazeGrid; 
    private Stack<Vector2Int> stack = new Stack<Vector2Int>();
    
    // Guardamos las posiciones calculadas para instanciar al final
    private Vector2Int startPositionCoords;
    private Vector2Int endPositionCoords;

    public static MazeGenerator Instance;

    void Awake() { Instance = this; }

    void Start()
    {
        if (width % 2 == 0) width++;
        if (height % 2 == 0) height++;
        GenerateMaze();
    }

    void GenerateMaze()
    {
        // 1. Limpiar la escena ANTES de hacer nada
        ClearMaze();

        mazeGrid = new int[width, height];

        // 2. Llenar memoria de muros
        for (int x = 0; x < width; x++)
            for (int y = 0; y < height; y++)
                mazeGrid[x, y] = 1;

        // 3. Algoritmo Backtracker (Pasillos internos)
        Vector2Int current = new Vector2Int(1, 1);
        mazeGrid[current.x, current.y] = 0;
        stack.Push(current);

        while (stack.Count > 0)
        {
            current = stack.Peek();
            List<Vector2Int> neighbors = GetUnvisitedNeighbors(current);

            if (neighbors.Count > 0)
            {
                Vector2Int chosen = neighbors[Random.Range(0, neighbors.Count)];
                Vector2Int wallToRemove = (current + chosen) / 2;
                mazeGrid[wallToRemove.x, wallToRemove.y] = 0;
                mazeGrid[chosen.x, chosen.y] = 0;
                stack.Push(chosen);
            }
            else
            {
                stack.Pop();
            }
        }

        // 4. Calcular Entrada y Salida (Lógica)
        CalculateEntranceAndExit();

        // 5. Dibujar Muros y Suelos
        DrawMap();

        // 6. Instanciar Objetos Especiales (Ahora que el mapa está listo)
        SpawnSpecialObjects();
    }

    void ClearMaze()
    {
        foreach (Transform child in transform) Destroy(child.gameObject);
    }

    void CalculateEntranceAndExit()
    {
        List<Vector2Int> possibleExits = new List<Vector2Int>();

        // Buscar bordes impares
        for (int x = 1; x < width - 1; x += 2)
        {
            possibleExits.Add(new Vector2Int(x, 0));
            possibleExits.Add(new Vector2Int(x, height - 1));
        }
        for (int y = 1; y < height - 1; y += 2)
        {
            possibleExits.Add(new Vector2Int(0, y));
            possibleExits.Add(new Vector2Int(width - 1, y));
        }

        int rndStart = Random.Range(0, possibleExits.Count);
        startPositionCoords = possibleExits[rndStart];
        possibleExits.RemoveAt(rndStart);

        int rndEnd = Random.Range(0, possibleExits.Count);
        endPositionCoords = possibleExits[rndEnd];

        // Romper muros en memoria
        mazeGrid[startPositionCoords.x, startPositionCoords.y] = 0;
        mazeGrid[endPositionCoords.x, endPositionCoords.y] = 0;
    }

    void DrawMap()
    {
        for (int x = 0; x < width; x++)
        {
            for (int y = 0; y < height; y++)
            {
                Vector3 pos = new Vector3(x * cellSize, 0, y * cellSize);
                if (mazeGrid[x, y] == 1) Instantiate(wallPrefab, pos, Quaternion.identity, transform);
                else Instantiate(floorPrefab, pos, Quaternion.identity, transform);
            }
        }
    }

    void SpawnSpecialObjects()
    {
        // Instanciar Entrada
        Vector3 startPosWorld = new Vector3(startPositionCoords.x * cellSize, 0.5f, startPositionCoords.y * cellSize);
        Instantiate(startPrefab, startPosWorld, Quaternion.identity, transform);

        // Instanciar Salida
        Vector3 endPosWorld = new Vector3(endPositionCoords.x * cellSize, 0.5f, endPositionCoords.y * cellSize);
        Instantiate(endPrefab, endPosWorld, Quaternion.identity, transform);

        // Instanciar Jugador
        if (playerPrefab != null)
        {
            Instantiate(playerPrefab, startPosWorld, Quaternion.identity);
        }
    }

    List<Vector2Int> GetUnvisitedNeighbors(Vector2Int cell)
    {
        List<Vector2Int> neighbors = new List<Vector2Int>();
        Vector2Int[] directions = { Vector2Int.up * 2, Vector2Int.down * 2, Vector2Int.left * 2, Vector2Int.right * 2 };

        foreach (var dir in directions)
        {
            Vector2Int next = cell + dir;
            if (next.x > 0 && next.x < width - 1 && next.y > 0 && next.y < height - 1)
            {
                if (mazeGrid[next.x, next.y] == 1) neighbors.Add(next);
            }
        }
        return neighbors;
    }
    
    public bool IsWall(int x, int y)
    {
        if (x < 0 || x >= width || y < 0 || y >= height) return true;
        return mazeGrid[x, y] == 1;
    }
}