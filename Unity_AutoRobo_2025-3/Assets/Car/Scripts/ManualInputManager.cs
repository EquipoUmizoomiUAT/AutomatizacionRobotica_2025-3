using UnityEngine;
using System;

public class ManualInputManager : MonoBehaviour
{
    public static event Action<ManualCarMovement.MovementState> OnMovementStateChange;
    public static event Action<ManualCarMovement.SteeringState> OnSteeringStateChange;

    private ManualCarMovement.MovementState _currentMovementState = ManualCarMovement.MovementState.Idle;
    private ManualCarMovement.SteeringState _currentSteeringState = ManualCarMovement.SteeringState.Straight;

    private void Update()
    {
        HandleManualInput();
    }

    private void HandleManualInput()
    {
        if (Input.GetKeyDown(KeyCode.W) && _currentMovementState != ManualCarMovement.MovementState.Forward)
        {
            _currentMovementState = ManualCarMovement.MovementState.Forward;
            OnMovementStateChange?.Invoke(_currentMovementState);
        }
        else if (Input.GetKeyDown(KeyCode.S) && _currentMovementState != ManualCarMovement.MovementState.Backward)
        {
            _currentMovementState = ManualCarMovement.MovementState.Backward;
            OnMovementStateChange?.Invoke(_currentMovementState);
        }
        else if (Input.GetKeyDown(KeyCode.Space) && _currentMovementState != ManualCarMovement.MovementState.Idle)
        {
            _currentMovementState = ManualCarMovement.MovementState.Idle;
            OnMovementStateChange?.Invoke(_currentMovementState);
        }

        if (Input.GetKeyDown(KeyCode.A) && _currentSteeringState != ManualCarMovement.SteeringState.Left)
        {
            _currentSteeringState = ManualCarMovement.SteeringState.Left;
            OnSteeringStateChange?.Invoke(_currentSteeringState);
        }
        else if (Input.GetKeyDown(KeyCode.D) && _currentSteeringState != ManualCarMovement.SteeringState.Right)
        {
            _currentSteeringState = ManualCarMovement.SteeringState.Right;
            OnSteeringStateChange?.Invoke(_currentSteeringState);
        }
        else if (Input.GetKeyDown(KeyCode.Q) && _currentSteeringState != ManualCarMovement.SteeringState.Straight)
        {
            _currentSteeringState = ManualCarMovement.SteeringState.Straight;
            OnSteeringStateChange?.Invoke(_currentSteeringState);
        }
    }
}