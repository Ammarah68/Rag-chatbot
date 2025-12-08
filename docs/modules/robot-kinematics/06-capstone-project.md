---
title: Capstone Project
description: Bringing everything together in a simulation project.
order: 6
---

# Chapter 6: Capstone Project

Congratulations on making it to the final chapter of this module! It's time to combine everything you've learned into a capstone project. Below are two project ideas. Choose one that interests you and try to implement it.

## Project 1: 2D Plotter Simulation

In this project, you will simulate a 2-DOF robot arm that can draw letters or simple shapes.

### Objectives
-   Implement the forward and inverse kinematics for a 2-DOF planar robot arm.
-   Define a trajectory for a simple shape (e.g., a letter 'L' or a triangle).
-   Simulate the robot arm following the trajectory.
-   Visualize the result as an animation.

### Steps
1.  **Set up your environment**: Choose a programming language like Python with a plotting library (e.g., Matplotlib).
2.  **Implement Kinematics**: Write functions for both forward and inverse kinematics. Remember to handle multiple solutions for the inverse kinematics.
3.  **Define the Shape**: Create a list of `(x, y)` points that define the shape you want to draw.
4.  **Generate the Trajectory**: Create a smooth trajectory that moves between the points of your shape.
5.  **Run the Simulation**: For each point in your trajectory, calculate the required joint angles using your inverse kinematics function.
6.  **Visualize**: Plot the robot arm at each step to create an animation of it drawing the shape.

## Project 2: Pick and Place Simulation

This project is a bit more advanced and simulates a common industrial robotics task. You will simulate a 3-DOF arm picking up an object and placing it somewhere else.

### Objectives
-   Implement the forward and inverse kinematics for a 3-DOF planar robot arm (you can add a third link to our 2-DOF arm).
-   Define a pick-and-place sequence.
-   Simulate the robot performing the task.

### Steps
1.  **Extend to 3-DOF**: Modify your kinematics functions to work for a 3-DOF arm.
2.  **Define the Task**:
    -   Define a "pick" location and a "place" location.
    -   Define a "safe" height that the robot must lift the object to before moving it.
3.  **Plan the Trajectory**: The trajectory will have several segments:
    -   Move from a "home" position to above the pick location.
    -   Move down to the pick location.
    -   Move up to the safe height.
    -   Move to above the place location.
    -   Move down to the place location.
    -   Return to the home position.
4.  **Run and Visualize**: As in the first project, simulate and visualize the robot's motion.

These projects will give you a solid practical understanding of robot kinematics. Good luck!
