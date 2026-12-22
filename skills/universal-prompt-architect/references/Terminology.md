# Everyday language → technical options
Use the smallest relevant entry. The last column is a way to check the interpretation, not a mandatory additional deliverable.

## Game development
| What you hear | Possible technical interpretation | Check or preserve |
|---|---|---|
| Movement feels slippery | Deceleration, ground friction, stopping distance | Release input at equal speed. Compare travel |
| Jump sometimes ignores me | Input buffering before landing, coyote time after leaving an edge | Test early and late presses separately |
| It feels delayed | Input latency, animation startup, frame pacing | Measure input to first visible response before tuning |
| Make landings feel heavier | Landing pose compression, recovery timing, audio transient | Keep movement responsive and jump height unchanged |
| Camera is fighting me | Follow damping, dead zone, collision avoidance | Compare a turn in open space and near walls |
| Enemies get stuck | Navigation mesh, pathfinding, avoidance, state transitions | Repeat the same route through a narrow passage |
| Too much grinding | Reward cadence, progression curve, time to unlock | Compare typical sessions per unlock |
| The room is confusing | Sightlines, landmarks, encounter layout, affordances | Can a newcomer find the exit unaided? |
| Objects feel dead | Interaction prompts, state feedback, reset behavior | Try repeating the action |
| Characters are stiff | Rig, animation blending, anticipation, follow-through | Check transitions and foot sliding |
| The props look wrong | Scale, pivot, material roughness, light direction | Compare to a known-size object |
| Screen is busy | HUD hierarchy, salience, effects density | Can the player find critical status at a glance? |
| Stutters sometimes | Frame-time spikes, shader compilation, asset streaming | Capture a trace under the same scene load |
| My fix broke something | Regression, reproduction steps, build parity | Check packaged build and prior scenario |

[Godot camera controls](https://docs.godotengine.org/en/stable/classes/class_camera2d.html) · [AnimationTree](https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html)

## Advertising, sales and graphics
| What you hear | Possible technical interpretation | Check or preserve |
|---|---|---|
| Why should they pick me? | Positioning, value proposition, differentiation | Give one supported benefit for a named buyer |
| Who actually wants this? | Audience segmentation, buying triggers, objections | Separate evidence from persona assumptions |
| What are others doing? | Competitive positioning, offer comparison | Compare like-for-like terms and dates |
| Premium without being loud | Negative space, type hierarchy, restrained copy | Keep price and offer easy to find |
| Make it pop | Focal contrast, scale, hierarchy | Identify which element should draw attention first |
| Sounds like a robot | Brand voice, concrete verbs, conversational cadence | Read aloud, preserve factual claims |
| People look but never book | Conversion funnel, call to action, form abandonment | Measure completed bookings per eligible visit |
| Ads cost too much | Cost per acquisition, return on ad spend, attribution window | Confirm conversion event, spend and dates |
| They click but don't buy | Click-through rate versus purchase conversion | State denominator and channel for each rate |
| Follow up with leads | CRM segmentation, lifecycle sequence, suppression | Confirm consent and stop conditions before sending |
| Keep posts consistent | Content pillars, channel cadence, editorial calendar | Match each format to its audience |
| Logo looks fuzzy | Vector artwork, raster resolution, export scale | Inspect small and large sizes |
| Cards cut off the edges | Trim size, bleed, safe area, crop marks | Use printer dimensions |
| Wrap this around a box | Dieline, folds, panel order | Check a folded proof |
| Clean up the product photo | White balance, masking, retouching | Preserve product color and features |

[Google Ads conversion rates](https://support.google.com/google-ads/answer/2684489) · [Adobe print marks](https://helpx.adobe.com/illustrator/desktop/manage-objects/edit-objects/create-and-manage-crop-marks.html)

## Video, motion and sound
| What you hear | Possible technical interpretation | Check or preserve |
|---|---|---|
| Start the next voice early | J-cut | Incoming audio precedes the new picture |
| Let them keep talking over the next shot | L-cut | Outgoing audio continues after picture change |
| Show what I'm talking about | B-roll, cutaway, insert | Match image to spoken claim |
| Feels slow | Hook placement, shot duration, pacing | Check time until the first meaningful beat |
| Make the logo glide | Keyframes, easing, motion curves | No abrupt start or unintended overshoot |
| Make it cinematic | Framing, depth of field, lighting, camera movement, color grade | Clarify desired quality before applying a look |
| Music buries speech | Dialogue intelligibility, ducking, dynamic range | Listen on phone speakers |
| Music should feel more urgent | Tempo, rhythmic density, articulation | Compare a short passage at matched loudness |
| It gets cut off on mobile | Aspect ratio, safe zones, caption placement | Preview the intended channel crop |

[Adobe on split edits](https://www.adobe.com/creativecloud/video/post-production/cuts-in-film/l-and-j-cut.html)

## Websites and commerce
| What you hear | Possible technical interpretation | Check or preserve |
|---|---|---|
| Takes forever to show up | Largest Contentful Paint (LCP), critical resources | Measure main content on representative devices |
| Slow when I tap | Interaction to Next Paint (INP), main thread work | Profile a real interaction |
| Page jumps around | Cumulative Layout Shift (CLS), unreserved media space | Check during image and font load |
| Looks bad on phones | Responsive layout, breakpoints, reflow | Check narrow screens and zoom |
| Hard to navigate | Information architecture, labels, keyboard focus | Complete a main task with keyboard only |
| Hard to read | Contrast, line length, type scale | Test at normal and enlarged text |
| Can't find us online | Search intent, indexing, local SEO | Check discoverability separately from ranking |
| Shoppers give up | Checkout friction, validation, cart abandonment | Test with sample data without purchases |

[Web Vitals](https://web.dev/articles/vitals) · [W3C accessibility](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast)

## Research, prototyping and delivery
| What you hear | Possible technical interpretation | Check or preserve |
|---|---|---|
| Did they really say that? | Primary source verification, speaker attribution, timestamp | Inspect original context |
| Who inspired this? | Citation tracing, provenance | Distinguish documented influence from resemblance |
| Does everyone agree? | Triangulation, conflicting findings, sampling bias | Identify independent evidence and dissent |
| Why does it work? | Mechanism hypothesis, confounding factors | Separate correlation from cause |
| Show me how it might look | Low-fidelity mockup, storyboard, style frame | Choose a cheap preview matching the decision |
| Let me try it | Interactive prototype, vertical slice | One representative usable path |
| Is it even possible? | Feasibility spike, proof of concept | Test the riskiest assumption |
| Compare three versions | Controlled variants versus bundled concepts | Keep shared constraints fixed and changes visible |
| Which one works better? | Usability test or randomized A/B test | Label predictions separately from measured outcomes |
| Mix those together | Component selection, dependency mapping, integration | Preserve originals and check the composite |
| Build the simplest useful version | Minimum viable product, scope exclusions, acceptance criteria | Identify the one outcome a real user needs |
| Pick up where we left off | Checkpoint, decision log, handoff | Verify current files before repeating work |

[GOV.UK prototyping guidance](https://www.gov.uk/service-manual/design/making-prototypes)
