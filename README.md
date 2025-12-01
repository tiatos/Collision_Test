# Collision Simulation (Pygame)

This project simulates a one-dimensional elastic collision between two squares using **Pygame**.
The program takes user-defined initial velocities, masses, and sizes for each square and visualizes their motion, wall interactions, and collisions in real time.

## Features

* Real-time 1D collision simulation with two blocks.
* User input for:
  * Initial velocities
  * Masses
  * Square sizes
* Collision counter displayed on screen.
* Velocity updates computed using the elastic collision formula.
* Wall reflection and block–block collision handling.

## Requirements

* Python 3.x
* Pygame

Install dependencies:

```bash
pip install pygame
```

## Running the Simulation

Execute the script in a terminal:

```bash
python main.py
```

You will be prompted to enter:

1. Initial velocity of square 1
2. Initial velocity of square 2
3. Mass of square 1
4. Mass of square 2
5. Side length of each square

The two blocks will then appear on opposite sides of the screen and begin moving toward each other based on the parameters you provided.

## How It Works

The simulation updates positions every frame based on velocity.
When blocks collide, their velocities are recalculated using:

```
v_final = ((m1 - m2) / (m1 + m2)) * v1 + (2 * m2 / (m1 + m2)) * v2
```
All collisions are fully elastic.

## Purpose

This project serves as a simple physics visualization and as a Pygame practice exercise involving motion, collision detection, and user interaction.
