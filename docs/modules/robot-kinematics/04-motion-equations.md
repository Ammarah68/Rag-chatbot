---
title: Motion Equations
description: Generating trajectories for robot motion.
order: 4
---

# Chapter 4: Motion Equations

So far, we've learned how to find the robot's position. But how do we get it to move smoothly from one point to another? That's where **trajectory generation** and **motion equations** come in.

## Introduction to Trajectory Generation

A **trajectory** is a path that the robot's end-effector follows through space over time. Trajectory generation involves planning a sequence of positions, velocities, and accelerations for the robot to follow.

A good trajectory should be:
-   **Smooth**: No sudden jumps in position or velocity that could jerk the robot.
-   **Efficient**: Reaches the goal without unnecessary movements.
-   **Safe**: Avoids obstacles and stays within the robot's limits.

## Linear Paths in Task Space

The simplest trajectory is a straight line between two points in the task space.
Let's say we want to move from a starting point `P_start` to an ending point `P_end` in a total time `T`.

The equation for the position `P(t)` at any time `t` (from 0 to T) is:
`P(t) = P_start + (P_end - P_start) * (t / T)`

To make the motion smoother, we can use more advanced "blending" or "ease-in/ease-out" functions instead of a simple linear interpolation.

## Simple Velocity Control

Once we have a trajectory, we need to control the robot to follow it. This is where the **Jacobian**, which we briefly mentioned in the last chapter, becomes very useful.

The relationship between joint velocities (`q_dot`) and end-effector velocities (`P_dot`) is:
`P_dot = J(q) * q_dot`

Where `J(q)` is the Jacobian matrix, which depends on the current joint configuration `q`.

To control the robot, we can invert this relationship:
`q_dot = J_inverse(q) * P_dot`

So, at each point in time, we can:
1.  Calculate the desired end-effector velocity `P_dot` from our trajectory plan.
2.  Calculate the Jacobian `J(q)` for the current joint angles `q`.
3.  Calculate the inverse of the Jacobian `J_inverse(q)`.
4.  Calculate the required joint velocities `q_dot`.
5.  Send these velocity commands to the robot's joint motors.

This is a fundamental concept in robot control, known as "resolved-rate motion control".

### Exercise

Imagine a robot needs to move its gripper from `(5, 10)` to `(15, 10)` in 2 seconds.
1.  What is the position of the gripper at `t = 1` second?
2.  What is the velocity of the gripper?
