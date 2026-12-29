---
title: Two Weeks with a Robot Arm on Wheels
date: 2026-12-28
summary: How five of us taught a small open-source robot to tidy a tabletop at the TRC Hackathon 2026, with help from simulation and generated video.
cover: /assets/blog/trc-hackathon/run.jpg
share_image: /assets/blog/trc-hackathon/share.jpg
share_alt: Our robot arm on wheels in the contest booth
cover_video: /assets/blog/trc-hackathon/run-small.mp4
hero: /assets/blog/trc-hackathon/run.mp4
hero_caption: A full autonomous run at our contest booth, sped up 10×.
---
Our team, NTU RLL, won second place at the TRC Hackathon 2026 with a low-cost mobile manipulator that sorts objects on a tabletop. We also took home a special award from ITRI and the Administration for Digital Industries. Here is what we built, how we trained it, and what the last week was really like.

![Our team with the awards, and the robot on top.](/assets/blog/trc-hackathon/team.jpg)

## What is the TRC Hackathon?

The [Taiwan Robotics Conference](https://2026-taiwan-robotics-conference.techorange.com/) (TRC) 2026 took place on December 9 at Academia Sinica in Taipei. Its robot learning hackathon, with NVIDIA as technical partner, asked teams to choose a task and solve it with a learned policy on a real SO-101 arm. Fifteen teams reached the final, which was judged on a pitch and a live demo. We had about two weeks between the opening workshop and the final.

## Our goal: household mobile manipulation

Household robots need to work beyond one fixed spot, and they shouldn't need expensive hardware. We chose tabletop tidying as a small version of that problem: tools go in the blue box, screws in the green box, and markers in the pen holder.

![The task: put every item where it belongs.](/assets/blog/trc-hackathon/task.jpg)

Mobility makes this harder. Whenever the base stops somewhere new, the camera view changes, so the policy needs varied training data. Recording all of it by hand is slow, and that is why we focused on synthetic data.

## The robot

- **Base:** [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi), an open-source base with three omni wheels
- **Arm:** [SO-101](https://github.com/TheRobotStudio/SO-ARM100), the arm shared by every team
- **Gripper:** [ParaFlex](https://github.com/FrederikHasecke/paraflex-gripper), a soft gripper that bends around objects
- **Cameras:** two RGB cameras, on the base and the wrist, with no depth sensor
- **Software:** [LeRobot](https://github.com/huggingface/lerobot) for recording and training

![Our LeKiwi, with the SO-101 arm and ParaFlex gripper.](/assets/blog/trc-hackathon/robot.jpg)

Every design here is open. Without the open-source robotics community, two weeks would not have been enough.

## Three sources of data

**Real demonstrations.** We recorded more than 700 episodes of the task by teleoperation, across two booth setups.

![Collecting demonstrations by teleoperation.](/assets/blog/trc-hackathon/teleop.jpg)

**Isaac Sim and Isaac Lab.** We rebuilt the booth in simulation from photos and caliper measurements, then replayed real recordings to check the match. Using segments of our real demonstrations, we generated about 1,500 new episodes with different object, container and robot positions.

![The same motion on the real robot and in Isaac Sim.](/assets/blog/trc-hackathon/real2sim.mp4)

![Generated layouts, seen from the base and wrist cameras.](/assets/blog/trc-hackathon/isaac-layouts.mp4)

**Cosmos.** Cosmos Transfer changed the surroundings in our real videos while the recorded actions stayed the same. We checked every clip by eye. Only 32 of 61 were usable, mostly because the model added containers that weren't there.

![From left: real recording, task mask, Cosmos output.](/assets/blog/trc-hackathon/cosmos-steps.mp4)

## Trying different policies

We fine-tuned several vision-language-action models, including SmolVLA, π0.5 and GR00T N1.7, along with simpler baselines such as ACT and Diffusion Policy. π0.5 became our main one. Seeing how differently each model moved the same robot was one of the best parts of the project.

## The last week

Written down like this, it all sounds tidy. It wasn't. I was leading the team, and right before the competition I was also grinding for the RSS deadline. By the time that was over, we had one week left. The robot still had trouble picking things up, and we hadn't even started on navigation or on finding objects.

So we worked day and night for that last week. By the final, the robot could find the items, drive to them and sort them on its own. I couldn't have done it without my teammates, who came through when it mattered most.

## The final day

There were many other cool projects at the final, and it was fun to see what each team had done with the same arm. When it was our turn, the judges gathered around our booth, and they were extremely excited when they saw our robot at work. After the week we'd had, that was the best reward.

![Judges and visitors around our booth at the final.](/assets/blog/trc-hackathon/final-day.jpg)

## What's still open

- We haven't measured how much each kind of synthetic data improves the real robot.
- The robot stops where it can reach an item, but some spots give the policy a better chance of success than others. We'd like it to learn the best one, inspired by [N2M](https://icml.cc/virtual/2026/poster/60605) (ICML 2026).
- The arm and base take turns. We'd like them to move together.

## Thanks

Thank you to TechOrange, Hennes and NVIDIA for making this experience possible.

Most of all, thank you to my teammates: Huan-Tsung Tseng, Kai-Chi Hsu, Fu-Hsiang Chang and Hung-An Chen.
