--- 
title: Introduction to Robot Kinematics
description: Understanding the fundamentals of robot kinematics.
order: 1
---

# Chapter 1: Introduction to Robot Kinematics

Welcome to the fascinating world of robot kinematics! This chapter will introduce you to the fundamental concepts that form the basis of understanding and controlling robot movements.

## What is Kinematics?

In simple terms, **kinematics** is the study of motion without considering the forces that cause it. For robots, it's all about the geometry of their movement. We want to answer questions like:

- If we know the angles of a robot's joints, where is its hand (or end-effector)?
- To place the robot's hand at a specific point in space, what should the joint angles be?

Kinematics provides the mathematical tools to describe the position, orientation, and movement of a robot.

## Configuration Space vs. Task Space

To understand robot motion, we need to think about two different "spaces":

- **Configuration Space (C-Space)**: This is the space of all possible joint configurations. For a simple robot arm, the configuration is just a list of its joint angles. It describes the robot's internal state.

- **Task Space**: This is the space where the robot's end-effector operates. For example, the (x, y, z) position of the robot's hand is a point in the task space. It describes the robot's external state or goal.

The core of kinematics is about mapping between these two spaces.

## Degrees of Freedom (DOF)

The **Degrees of Freedom (DOF)** of a robot is the number of independent parameters required to completely define its configuration. In simpler terms, it's the number of joints that can move independently.

- A simple light switch has 1 DOF (on or off).
- A human arm has about 7 DOF.
- The number of DOF determines the robot's maneuverability and the complexity of its kinematics.

## Example: A 2-DOF Planar Robot Arm

Let's consider a simple robot arm that moves in a 2D plane. It has two revolute (rotating) joints and two links of length L1 and L2.

```
  (L2)
    \
     \ q2
      * (x,y)
     /
    /
(L1)
  /
 / q1
---
```

- **Configuration Space**: The configuration is defined by the two joint angles, `(q1, q2)`.
- **Task Space**: The position of the end-effector is a point in the 2D plane, `(x, y)`.
- **DOF**: This robot has 2 DOF.

In the next chapter, we will learn how to calculate the `(x, y)` position from the joint angles `(q1, q2)`. This is called **forward kinematics**.

### Quick Exercise

1.  If L1 = 10cm and L2 = 8cm, and the joint angles are q1 = 90 degrees and q2 = 0 degrees, what do you think the (x, y) position of the end-effector will be?
2.  Can this robot reach any (x, y) point in the plane? Why or why not?

```