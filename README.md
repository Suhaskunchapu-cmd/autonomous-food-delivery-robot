# 🍽️ Autonomous Food Delivery Robot

BTech Final-Year Project · Robotics & Automation · Jain University, India (2022)
Team project (4 members) · Academic prototype

An indoor autonomous robot prototype that delivers food from a kitchen to customer tables, using pre-mapped navigation, A* path planning and obstacle avoidance. Demonstrated delivering to tables in a mock-up restaurant in our lab.

![3D concept animation: the robot plans an A* path, stops for a person, and delivers food to Table 3](images/concept_animation.gif)

*3D concept animation of how the robot works.* ▶️ [Watch the full animation](images/delivery_robot_animation.mp4)

## How it works
1. A customer orders using a digital menu at their table.
2. Each table has a unique identifier, so the robot knows its destination.
3. The restaurant layout is pre-mapped; the robot calculates the shortest route using the **A\* algorithm**.
4. An **ultrasonic sensor** detects people and objects in the path to avoid collisions.
5. A **gyroscope** tracks orientation and a **camera** supports localisation.
6. On arrival, the robot parks beside the table and its **display** shows *"Your food is ready!"* so the customer can take their food.

## Hardware
| Component | Purpose |
|---|---|
| Raspberry Pi 3B+ | Path planning, camera and gyroscope processing |
| Arduino Uno | Motor control |
| L298N motor driver + 4 geared DC motors | 4-wheel drive |
| Ultrasonic sensor | Obstacle detection |
| Gyroscope | Orientation |
| Webcam | Localisation |
| Lead-acid battery | Power |

## Software
Python · OpenCV · A* path planning

## Code: A* table routing

The [`code/`](code) folder has a working Python version of the robot's route planner:

- [`restaurant_map.py`](code/restaurant_map.py): the pre-mapped restaurant as a grid (walls, kitchen counter, tables with IDs and a serving spot for each)
- [`astar.py`](code/astar.py): A* search from the kitchen to a table, explained line by line
- [`deliver.py`](code/deliver.py): plans a delivery and draws the route; `--person` simulates the ultrasonic sensor spotting someone, so the robot stops and re-plans
- [`test_astar.py`](code/test_astar.py): checks that every table is reachable and routes only use free cells

```bash
cd code
pip install -r requirements.txt
python deliver.py 3            # route to Table 3
python deliver.py 3 --person   # person in the way: stop and re-plan
```

| Route to Table 3 | Person detected: re-planned route |
|---|---|
| ![](images/route_table_3.png) | ![](images/replan_table_3.png) |

> **Note:** the robot's original 2022 code was written by a teammate. This is a re-implementation added in 2026, written with AI assistance, to document how the table routing works. I can walk through and explain every part of it.

## How A* works here
A* picks the next grid cell with the lowest **f(n) = g(n) + h(n)**, where *g* is the cost from the start and *h* is a heuristic estimate to the goal — giving the shortest path to the table on the pre-mapped layout.

## My role
I worked on most of the hardware side, together with the team:
- **Built the chassis** and mounted the 4-wheel drive system
- **Wired the motors and sensors** (L298N driver, DC motors, ultrasonic sensor, gyroscope, camera) to the Arduino and Raspberry Pi
- **Reviewed the A\* path-planning code** (written by a teammate) and helped get it running on the robot
- **Tested the robot** in a mock-up restaurant in our lab

## Design decisions
- We first planned a **servo arm** to place the food on the table, but it wasn't reliable enough, so we switched to a simpler approach: the robot parks next to the table and the display tells the customer their food is ready.
- With **no university funding**, we used a low-cost **ultrasonic sensor and webcam** instead of LiDAR.

## Future improvements
- **LiDAR** for live mapping and better obstacle detection
- Larger chassis and stronger motors for heavier loads
- Improved human–machine interface

## The real prototype

Early driving test of the chassis I built: 4 geared DC motors on a black base plate, with the wiring and battery pack on top.

![Driving test of the real robot chassis](images/chassis_test.gif)
