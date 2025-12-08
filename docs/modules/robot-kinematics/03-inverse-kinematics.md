--- 
title: Inverse Kinematics
description: Calculating joint angles from the end-effector position.
order: 3
---

# Chapter 3: Inverse Kinematics

Now we tackle the other side of the coin: **inverse kinematics**. Given a desired position and orientation for the end-effector, what are the corresponding joint angles? This is a much harder problem than forward kinematics, but it's crucial for controlling a robot.

## The Challenges of Inverse Kinematics

-   **Multiple Solutions**: For a given end-effector position, there can be multiple possible joint configurations to reach it (e.g., "elbow up" vs. "elbow down").
-   **No Solution**: The desired position might be outside the robot's workspace.
-   **Complexity**: The equations for inverse kinematics are often complex and non-linear.

## Analytical vs. Numerical Solutions

There are two main approaches to solving inverse kinematics problems:

-   **Analytical (or Closed-Form) Solutions**: These are exact solutions found by solving the kinematic equations algebraically. They are fast and provide all possible solutions. However, they can only be found for simpler robots.

-   **Numerical Solutions**: These use iterative algorithms to find an approximate solution. They are more general and can be used for complex robots, but they can be slower and might get stuck in local minima.

## Geometric Solution for a 2-DOF Planar Arm

For our 2-DOF planar arm, we can find an analytical solution using simple geometry.
Given a desired end-effector position `(x, y)`, we want to find the angles `(q1, q2)`.

```
      /
     /
  (L2) \
    \   \ q2
     * (x,y)
    / \
   /   \
(L1)    D
  /      \
 / q1     \
--- (0,0) ---
```

We can use the law of cosines to find the angle `q2`:
`x^2 + y^2 = L1^2 + L2^2 - 2 * L1 * L2 * cos(pi - q2)`
Solving for `q2`, we get:
`cos(q2) = (x^2 + y^2 - L1^2 - L2^2) / (2 * L1 * L2)`
`q2 = atan2(sqrt(1 - cos(q2)^2), cos(q2))` (This gives the "elbow down" solution. The "elbow up" solution would be `-q2`).

Then, we can find `q1` using trigonometry:
`q1 = atan2(y, x) - atan2(L2 * sin(q2), L1 + L2 * cos(q2))`

### Step-by-Step Calculation Example

Let's say L1 = 10, L2 = 10, and we want to reach `(x, y) = (10, 10)`.

1.  **Calculate cos(q2)**:
    `cos(q2) = (10^2 + 10^2 - 10^2 - 10^2) / (2 * 10 * 10) = 0 / 200 = 0`
2.  **Calculate q2**:
    If `cos(q2) = 0`, then `q2` can be `+90` degrees or `-90` degrees. Let's choose the "elbow down" solution, so `q2 = 90` degrees (pi/2 radians).
3.  **Calculate q1**:
    `q1 = atan2(10, 10) - atan2(10 * sin(pi/2), 10 + 10 * cos(pi/2))`
    `q1 = atan2(10, 10) - atan2(10 * 1, 10 + 10 * 0)`
    `q1 = atan2(10, 10) - atan2(10, 10)`
    `q1 = 45 degrees - 45 degrees = 0`

So, one solution is `(q1, q2) = (0, 90)`.

## Introduction to the Jacobian

For more complex robots, we often use the **Jacobian matrix**. The Jacobian relates the velocities of the joints to the velocities of the end-effector. It can also be used in numerical methods to solve inverse kinematics problems. We will explore this in more detail in a later module.

### Exercise

For the same robot (L1=10, L2=10), find the joint angles `(q1, q2)` to reach the point `(10 * sqrt(2), 0)`.

```
