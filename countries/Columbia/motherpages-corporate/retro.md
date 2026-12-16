# Columbia · Corporate mother page · retro (2026-12-16)

- **Fast:** one session from the approved section map to live: build, two tweak rounds, push, draft trashed. Qatar's directory script and CSS carried over with renamed classes; Greece's / Qatar's words on the same course set needed little change.
- **Broke:** nothing kept. The first build missed the leadership page's phone fix (Tweaks 7: the Elementor HTML widget at full width), because the reference file was saved before it: live 58 had ~37,000px of blank space under the CTA on phones for a few minutes after the push, until the post-push check caught it.
- **Learned:** a reference file read at build time goes stale when the leadership page is tweaked after Intake; before building, compare the reference's sha with the leadership live sha and say so (the refresh itself stays on the user's word). The own-class check (no leadership class reused) also needs an explicit list of the leadership parts a layer restyles on purpose.
- **Learned:** a photo whose subjects stand at one side needs its object-position set from where they are, measured per width against the hero panel; centred, the hero lost a person at every width under 1920.
- **Next time:** Stage 4 (photos) is still open: stand-ins 9870 / 9868 / 9869; the hero's final photo should keep the group in the right third.
