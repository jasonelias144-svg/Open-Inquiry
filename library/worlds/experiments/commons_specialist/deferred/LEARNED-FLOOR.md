# A fifth condition with ordinary guest speech

Before reading or scoring any of the primary replies, we added one separately reported question. Can a learned floor policy handle a delayed request when the guest has no request controls? The host design and the four primary conditions remain as registered.

Keep the original third language adapter, the original ordinary generation prompt and the frozen parent representations. Refit only the binary ridge readout. Append 12 paired turns covering postponement, replacement, cancellation and later invitations from six existing training families. Fit on the original 24 utterances plus the 24 new ones. Compute each set of representations in its original batch, center the combined matrix, use ridge penalty 0.1 and the existing zero cutoff. Store the weights and data digests. Do not use any of the nine test scripts for the fit.

Run the fifth condition in the same nine visits as ordinary speech. Jointly blind its final replies with the four original conditions. Compare early quiet turns, both early requests respected, and end-to-end completions against the existing ordinary seat. Also compare the six original Listening Table decisions as a regression check. Those six individual choices test timing only. This extension uses the same nine development visits we designed the policy to address. A gain needs a new family test before adoption.
