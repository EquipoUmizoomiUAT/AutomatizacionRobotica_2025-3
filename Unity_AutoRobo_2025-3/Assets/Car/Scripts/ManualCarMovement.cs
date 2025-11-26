using UnityEngine;
using TMPro;
using System;

public class ManualCarMovement : MonoBehaviour
{
    // Public enums for the other script to use
    public enum MovementState { Idle, Forward, Backward }
    public enum SteeringState { Straight, Left, Right }

    // Private variables with a leading underscore
    //private TextMeshProUGUI _stateText;

    private MovementState _currentMovementState = MovementState.Idle;
    private SteeringState _currentSteeringState = SteeringState.Straight;

    // Movement constants
    public float FORWARD_SPEED = 10f;
    public float BACKWARD_SPEED_FACTOR = 0.6f;
    public float TURN_SPEED = 60f;

    //private void Awake()
    //{
    //    FindAndAssignComponents();
    //}

    private void OnEnable()
    {
        ManualInputManager.OnMovementStateChange += OnMovementStateChange;
        ManualInputManager.OnSteeringStateChange += OnSteeringStateChange;
    }

    private void OnDisable()
    {
        ManualInputManager.OnMovementStateChange -= OnMovementStateChange;
        ManualInputManager.OnSteeringStateChange -= OnSteeringStateChange;
    }

    private void Update()
    {
        ApplyMovement();
        ApplySteering();
        //UpdateStateDisplay();
    }

    private void OnMovementStateChange(MovementState newState)
    {
        _currentMovementState = newState;
    }

    private void OnSteeringStateChange(SteeringState newState)
    {
        _currentSteeringState = newState;
    }

    private void ApplyMovement()
    {
        float currentSpeed = 0f;
        if (_currentMovementState == MovementState.Forward)
        {
            currentSpeed = FORWARD_SPEED;
        }
        else if (_currentMovementState == MovementState.Backward)
        {
            currentSpeed = -FORWARD_SPEED * BACKWARD_SPEED_FACTOR;
        }
        else
        {
            return;
        }

        transform.Translate(Vector3.forward * currentSpeed * Time.deltaTime, Space.Self);
    }

    private void ApplySteering()
    {
        if (_currentMovementState == MovementState.Idle)
        {
            return;
        }

        if (_currentSteeringState == SteeringState.Left)
        {
            transform.Rotate(Vector3.up, -TURN_SPEED * Time.deltaTime);
        }
        else if (_currentSteeringState == SteeringState.Right)
        {
            transform.Rotate(Vector3.up, TURN_SPEED * Time.deltaTime);
        }
    }

    //private void UpdateStateDisplay()
    //{
    //    if (_stateText == null) return;
    //    string movement = _currentMovementState.ToString();
    //    string steering = (_currentSteeringState == SteeringState.Straight) ? "" : $" ({_currentSteeringState})";
    //    _stateText.text = $"State: {movement}{steering}";
    //}

    //private void FindAndAssignComponents()
    //{
    //    GameObject uiObject = GameObject.Find("StateDisplay");
    //    if (uiObject != null)
    //    {
    //        _stateText = uiObject.GetComponent<TextMeshProUGUI>();
    //    }
    //    else
    //    {
    //        Debug.LogWarning("Could not find a UI object named 'StateDisplay'. State display will not work.");
    //    }
    //}
}