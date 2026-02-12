## 1.7 Limitations of the Proposed Solution

While working through what the tool would actually need to do, I kept coming back to things it fundamentally cannot solve. Some of these are deliberate choices about scope, but others are real limits of the approach itself.

The biggest one is that someone still needs to write the questions for each video. The whole system depends on questions already existing at specific timestamps, and creating application-level questions — the kind that actually test understanding, not just recall — requires someone who genuinely understands the content. If a student loads a random YouTube video at 9pm, questions will not exist for it unless someone has already authored them. That is essentially the same limitation Edpuzzle has, just from a different angle.

The other thing I realised — and this one is probably unfixable — is that the tool only works if a student actually chooses to use it. I designed it to be student-directed because anything that feels teacher-imposed gets abandoned, but that means it is entirely opt-in. Students like Jordan, who have basically checked out of revision altogether, are not going to voluntarily load something that makes it harder. The tool helps students who are already watching educational videos but doing so passively. It cannot reach the ones who are not watching at all.

The whole system also depends on YouTube's API staying free and stable. I chose YouTube because that is where students already revise — Freesciencelessons alone has over 900,000 subscribers — but that creates a dependency. If YouTube changes the API or restricts embedding, the tool breaks. And because videos stream from YouTube, there is no way to use it offline.

Finally, there are two features I kept thinking about but decided not to include: adaptive difficulty and spaced repetition. Adaptive difficulty would adjust questions based on whether a student is struggling or finding things too easy, which is what Mia described needing. Spaced repetition would tell students what to revise and when, which is exactly what Tyler kept coming back to. Both would genuinely make the tool more effective, but implementing either properly would mean the project becomes about algorithm design rather than video engagement.

The tool will not work for everyone, will not scale to every video, and cannot fix every problem I identified in my research. But for students who are already watching revision content passively, I think it addresses the core issue.
