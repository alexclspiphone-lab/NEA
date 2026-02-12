## 1.7 Limitations of the Proposed Solution

Before moving into the design phase, I need to acknowledge what this solution cannot do or where it faces constraints.

The most significant limitation is that the system depends on someone having already created questions for a specific video. If a student loads a random YouTube video at 9pm, questions won't exist for it unless someone has written them. For the scope of this NEA, I'll manually create questions for a selection of videos to demonstrate the concept works, but scaling to thousands of videos would require either a community contribution model like Quizlet's or AI-generated questions — both of which are beyond this project.

The tool also only works if students choose to use it. It cannot make students want to revise. Students like Jordan, who have fundamentally disengaged from academic work, won't voluntarily load something that makes revision harder. The system addresses passive consumption among students who are already watching educational videos, but it cannot solve the deeper motivational problem where a student simply chooses not to revise at all.

The entire system relies on YouTube's IFrame API remaining free, stable, and accessible. If YouTube changes the API, restricts embedding, or introduces rate limits, the tool would need significant updates. Additionally, because videos stream from YouTube, the tool requires a constant internet connection and cannot work offline.

Finally, two features that would improve effectiveness were deliberately excluded because they exceed A-level scope: adaptive difficulty and spaced repetition. Adaptive difficulty would help students like Mia when they struggle, and spaced repetition would guide students like Tyler on what to revise next. However, implementing these would require algorithmic complexity that risks turning the project into a scheduling system rather than a video engagement tool.

These are known constraints, and the tool still achieves its core purpose within them. The next step is to design how the features will actually work.
