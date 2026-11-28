# Resubmit the entry

HTTP 422 `entry_signature` means make.fun rejected the signed submission request, not the emoji output. Leave `main.py` unchanged. Applying these files alone does not sign or submit an entry.

1. Use the official unpacked kit for this competition and authenticate it to your make.fun account. Follow the kit's setup instructions for the exact repository URL, pushed commit SHA, and transcripts you want to submit. If you commit these repair files and want to submit that commit, prepare the kit for the new SHA.
2. Select the wallet you intend to use for payout. Keep its keypair file local and outside the repository and transcripts. Run `python submit_entry.py --kit-dir "/path/to/unpacked-kit" --keypair "/secure/path/to/wallet.json"`. This runs `node cli/makefun.mjs submit --keypair <file>` from inside the kit. The official CLI links the wallet to your account if needed, then generates a fresh signature and submits the entry.
3. Submit before `2026-11-28T11:55:00.000Z`. Signing and submitting in the same command avoids the 10-minute expiry window. If the repository URL, commit, or transcripts change, run the command again rather than reusing the rejected message and signature.
