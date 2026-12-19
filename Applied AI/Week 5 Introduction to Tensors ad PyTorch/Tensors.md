What is a Tensor -

A tensor in Deep Learning is simply a container that stores numbers in an organized way.

Deep learning models cannot directly understand images, text, videos or audio. We convert these into numbers, and tensors are used to store and process those numbers.

Scalar -> Just a numbet -> 0D Tensor

Vector -> A list of numbers -> 1D Tensor

Matrix -> A grid of numbers -> 2D Tensor

Tensor -> Cube/Hypercube -> 3D, 4D, 5D...

Shape -

// Inspecting multi-head attention tensor
[8, 12, 3, 64]

8 -> Batch Size
12 -> Attention Heads
3 -> Number of Tokens
64 -> Head Dimension

// Pro-tip: If you understand shape, you can read any model.

Matrix Transformation -

A matrix isn't just storage.
A matrix is a TRANSFORMATION.

It takes a vector in -> and gives a different vector out.

// It's a machine that processes data.

// Capabilities:

- Rotate
- Scale
- Stretch
- Reflect
- Project
- Transform meaning
