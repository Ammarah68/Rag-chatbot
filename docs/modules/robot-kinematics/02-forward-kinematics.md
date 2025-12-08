---
title: Forward Kinematics
description: Calculating the end-effector position from joint angles.
order: 2
---

# Chapter 2: Forward Kinematics

In the previous chapter, we introduced the basic concepts of kinematics. Now, we'll dive into **forward kinematics**, which is the process of calculating the position and orientation of the robot's end-effector given the values of the joint parameters.

## Coordinate Frames

To describe the position of each link in the robot arm, we attach a coordinate frame to it. By defining how these frames are related to each other, we can calculate the position of the final frame (the end-effector) relative to the base frame.

For our 2-DOF planar arm, we can define three frames:
-   **Frame 0**: The base of the robot.
-   **Frame 1**: The end of the first link (at the second joint).
-   **Frame 2**: The end-effector.

## Homogeneous Transformations

A **homogeneous transformation** is a 4x4 matrix that represents the transformation (rotation and translation) from one coordinate frame to another. This is a powerful tool in robotics because we can multiply these matrices together to find the overall transformation from the base to the end-effector.

A transformation from frame `i-1` to `i` for a revolute joint can be written as:

```
T(i-1, i) = [ cos(qi)  -sin(qi)  0  L(i-1) * cos(qi) ]
            [ sin(qi)   cos(qi)  0  L(i-1) * sin(qi) ]
            [ 0         0        1  0                ]
            [ 0         0        0  1                ]
```
*(Note: This is a simplified transformation for a planar robot. The full Denavit-Hartenberg convention is more general but also more complex.)*

## Forward Kinematics for a 2-DOF Arm

Let's derive the forward kinematics for our 2-DOF planar arm.

The transformation from the base (Frame 0) to the end of the first link (Frame 1) is `T(0, 1)`.
The transformation from Frame 1 to the end-effector (Frame 2) is `T(1, 2)`.

The total transformation from the base to the end-effector is:
`T(0, 2) = T(0, 1) * T(1, 2)`

By performing the matrix multiplication, we can find the `(x, y)` position of the end-effector in the last column of the resulting `T(0, 2)` matrix.

The equations for the (x, y) position of the end-effector are:
-   `x = L1 * cos(q1) + L2 * cos(q1 + q2)`
-   `y = L1 * sin(q1) + L2 * sin(q1 + q2)`

### Step-by-Step Calculation Example

Let's use the exercise from the previous chapter: L1 = 10cm, L2 = 8cm, q1 = 90 degrees, q2 = 0 degrees.
*(Remember to convert angles to radians for calculations: 90 degrees = pi/2 radians)*

1.  **Calculate x**:
    `x = 10 * cos(pi/2) + 8 * cos(pi/2 + 0)`
    `x = 10 * 0 + 8 * 0 = 0`

2.  **Calculate y**:
    `y = 10 * sin(pi/2) + 8 * sin(pi/2 + 0)`
    `y = 10 * 1 + 8 * 1 = 18`

So, the position of the end-effector is `(0, 18)`. This makes sense, as the arm is pointing straight up along the y-axis.

### Exercise

Calculate the end-effector position for the same robot arm with `q1 = 45` degrees and `q2 = -90` degrees.
