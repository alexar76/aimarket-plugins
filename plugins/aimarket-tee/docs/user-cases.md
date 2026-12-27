# aimarket-tee — User Cases

### You call a service that says it runs in a Nitro enclave

Ask it for an attestation document with your nonce, and check it with the PCR0 of the image you audited or built. You
learn that this image answers you, and which key it signs with. Do it before you send anything private.

### You run such a service

Give your callers the document, and sign a receipt for each call. They can later show that this image was given this
input and returned this output. Terminate the encryption inside the enclave, or its host reads the input.

### You keep evidence for a review

Store the document, the PCR0 you expected and the receipt. A reviewer can repeat the check later with `now` set to the
time of the call. It shows which image ran, not that the image or your process meets a standard.

## When it does not help

- The service runs on an ordinary server, or on Intel TDX, AMD SEV-SNP or Azure confidential VMs. There is no verifier
  for those here.
- You do not know which PCR0 to expect. A document without an expectation proves only that some enclave exists.
- You want payment to depend on an attestation. No AIMarket settlement does.
