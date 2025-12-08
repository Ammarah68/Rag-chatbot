---
title: Practical Examples and Exercises
description: Applying your kinematics knowledge.
order: 5
---

# Chapter 5: Practical Examples and Exercises

Now it's time to put your knowledge into practice! In this chapter, we'll work through some more detailed examples and exercises.

## Example 1: Forward Kinematics for a 3-DOF Arm

Let's consider a 3-DOF planar arm with three equal links of length L.
The forward kinematics equations are:
-   `x = L * cos(q1) + L * cos(q1 + q2) + L * cos(q1 + q2 + q3)`
-   `y = L * sin(q1) + L * sin(q1 + q2) + L * sin(q1 + q2 + q3)`

**Exercise**: If L=10, q1=30, q2=60, and q3=-90 degrees, what is the position of the end-effector?

## Example 2: Inverse Kinematics for a Pick-and-Place Task

A robot needs to pick up an object at `(20, 15)` and place it at `(20, -15)`.
The robot is our 2-DOF planar arm with L1=15 and L2=10.

**Part 1: Pick**
-   Calculate the joint angles `(q1, q2)` to reach `(20, 15)`.

**Part 2: Place**
-   Calculate the joint angles `(q1, q2)` to reach `(20, -15)`.

This is a common task in industrial robotics.

## Example 3: Simulating a Trajectory

Let's simulate our 2-DOF arm tracing a square.
The square has corners at `(10, 10)`, `(15, 10)`, `(15, 15)`, and `(10, 15)`.
The robot has L1=10 and L2=10.

**Steps:**
1.  **Plan the trajectory**: Define a sequence of points along the edges of the square.
2.  **For each point in the trajectory**:
    a.  Calculate the inverse kinematics to find the required joint angles `(q1, q2)`.
    b.  Store the joint angles.
3.  **Animate the result**: Plot the robot arm at each of the stored joint configurations to visualize the motion.

This exercise combines trajectory planning and inverse kinematics. You can try to write a simple program in a language like Python to perform this simulation.
