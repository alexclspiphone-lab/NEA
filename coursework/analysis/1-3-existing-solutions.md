## 1.3 Investigation of Existing Solutions

So I started looking at what's actually out there. I tried tools I already knew, researched ones I'd heard about, and specifically searched for anything that adds active engagement to video watching — which is how I ended up finding the one tool that came closest to what my stakeholders described.

I use YouTube for revision all the time — Freesciencelessons, TLMaths, Cognito. I've genuinely had YouTube running in the background while scrolling through my phone, which probably says everything about the problem. There's nothing stopping you from pressing play and zoning out completely, and no way to know whether you've actually taken anything in.

When I searched for tools that add questions to videos, I found Edpuzzle, and for a moment I thought someone had already solved this. It lets teachers embed questions at specific timestamps in a video — the video pauses, a question appears, and you can't continue without answering. It even has a feature that prevents skipping. Tyler had basically described this exact tool in his interview:

> "What if it just stopped and went 'right, what did I just say?'"

— without ever having heard of it. But the more I looked into it, the more I realised Edpuzzle is built entirely around classrooms. A teacher has to choose the video, write the questions, and assign it to a class. A student revising at home at 9pm with a random YouTube video can't use it. It's not that Edpuzzle is missing a feature — the whole thing was designed for a different situation.

And I could see Jordan's point applying here too — if it feels like a teacher is watching over your shoulder, students like him would never use it voluntarily. I also noticed that with Edpuzzle — and really all the tools I looked at — whoever creates the questions has to manually scrub through the video to figure out where the important moments are and what to ask about. I wondered if there was a way to speed that up, maybe by having the tool somehow analyse what the video is actually covering, but I wasn't sure if that was realistic for something I could build.

What Edpuzzle did confirm, though, is that the concept works. Pausing videos to force engagement is a real strategy, not just something my stakeholders imagined.

I've watched some Khan Academy videos for maths, and the exercises are genuinely good at testing application, not just definitions. What caught my attention was that students who answered questions *during* videos scored significantly higher than those who answered the same questions *after* watching. That backed up exactly what my stakeholders had been saying — especially Mia's point about feedback needing to happen during revision, not after.

But when I actually went through Khan Academy's interface, the exercises sit on a completely separate page from the videos. You can watch every video without ever touching the practice questions, and the content is mostly US-focused, so UK curriculum alignment is patchy.

Our school uses Seneca, and it's probably the closest thing I've seen to mixing content with testing as you go — you read a section and immediately get quizzed on it, so you can't just passively scroll through. But it only works with Seneca's own text-based material. You can't bring a YouTube video into Seneca and have it test you on that. And the application-style questions that would actually test understanding are locked behind a premium paywall.

Flashcard tools like Quizlet and Anki are good at testing recall on definitions and key terms — I've used Quizlet myself plenty of times. I looked into Anki because people online recommend it constantly, and the algorithm behind it is supposedly more effective, but even as someone studying CS I found it surprisingly complex to set up.

The bigger issue with both is that they're a completely separate workflow from video watching. You'd have to finish a video, then voluntarily open a flashcard app, which is exactly what Tyler meant when he said "I will always take the easy route if you let me." I've also seen Forest recommended for staying focused — it grows a virtual tree that dies if you leave the app. It addresses distraction, which is real, but it doesn't check whether you're learning. Mia watching the same video five times would count as five productive sessions.

To make sense of all this, I put together a comparison against the things my stakeholders said mattered most.

| Tool | Forces Engagement | Video Integration | Application Testing | Real-Time Feedback | Student-Directed | Simple |
|------|:-:|:-:|:-:|:-:|:-:|:-:|
| YouTube | No | Yes | No | No | Yes | Yes |
| Khan Academy | No | Own content only | Yes (exercises) | Yes (exercises) | Yes | Yes |
| Quizlet | No | No | No | Yes | Yes | Yes |
| Anki | No | No | No | Partial | Yes | No |
| Seneca | Partial | No | Weak | Partial | Yes | Yes |
| Edpuzzle | Yes | Yes | Weak (MCQ only) | Partial (MCQ only) | No | Partial |
| Forest | No | No | No | No | Yes | Yes |

What struck me when I laid everything out was that no single tool covers all of these. The video platforms have the content but don't check whether you're learning. The active recall tools test you but exist in a completely separate workflow from video. Edpuzzle is the only one that combines video with forced engagement, but it only works in teacher-controlled classrooms — a student revising independently can't use it.

The gap is exactly what Mia described:

> "I wish there was something that told me during revision, not after, that I haven't actually understood it yet."

Nothing currently does that for a student watching videos on their own. That's the space I want to focus on.
