title: Pesan Berantai
value: 625
description: An IT Director wants to send the exact same emergency password to three of his company's branch servers.

Each branch server already has its own RSA configuration (with different modulus values of $n$). To speed up his automation script, the Director configures the encryption process to use a small Public Exponent ($e = 3$) for all transmissions."

Each server has a different $n$, so the ciphertexts will definitely be different. This is guaranteed to be safe from hacking!" he thought.

Unfortunately, sending the exact same message to multiple destinations using RSA hides a fatal vulnerability if proper padding is not applied.

**Additional Information**
- Flag Format: `LKS{...}`