Make sure the ledger captures all of these decisions, please.


0207 - both "not present" codes remain deprecated.  Que Jira ticket to review them for retirement.

0272 - set them to deprecated.  Que Jira ticket to review for retirement.

0277 - set them to deprecated.  Que Jira ticket to review.  Note that this could be resolved by setting caseSensitive = false for the CodeSystem.

0278 - DC becomes retired / inactive.  All the rest, included BLOCKED, should be deprecated.  Situation is the same as 0277 regarding case sensitivity.  Que Jira ticket.

0279 - set them to deprecated.  Que Jira ticket to review.  Note that this could be resolved by setting caseSensitive = false for the CodeSystem.

0281 - set them to deprecated.  Que Jira ticket to review.  Note that this could be resolved by setting caseSensitive = false for the CodeSystem.

0291 - retire them

0294 - set them to deprecated.  Que Jira ticket to review.  Note that this could be resolved by setting caseSensitive = false for the CodeSystem.

0354 - WTF! This is a nasty mess.  I don't want to touch this at all.  This needs a separate Jira ticket to address several issues: the display and definition values are inappropriate.  Those values are the message types that use the message structure in question.  Useful information but not appropriate for display or definition as they are now.  The description of the code system does not limit the concepts to only structures used in the current version of v2 so that brings into question whether any of the concepts should be deprecated.  That needs clarification before any decisions regarding deprecation or retirement are made.

0359 - deprecate "2 and higher" and "2 ...".  Retire "..."

0365, 0366, 0367 - retire them

0391 - For the ones that are duplicates save for a missing underscore, I'm going to make a bit of a line ball call as say those get retired.  etc definitely gets retired.  The ones that are active in THO but missing from Ch2c follow normal rule and become deprecated.

0396 - follow normal rule and deprecate.  FYI, 0396 is a special case and is getting some attention now from both TSMG and v2mgmt.

0418 - retire

0440 - don't touch this.  This is a mess similar to 0354 and needs a Jira ticket.  It needs clarification of which version of v2 it applies to.  There are currently a lot of active concepts in THO that also say they are withdrawn (CE, CK, etc.), which make no sense.  Note that the concepts with status = "B" should be changed to "deprecated" in this IG.

0474 - deprecate them