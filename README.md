# Python Learning

Small Python exercises for learning the basics of input, variables, arithmetic,
and formatted output.

## Examples

### Division and remainder

The [`hello_world/hello.py`](./hello_world/hello.py)
example asks for a numerator and denominator, then prints both the division result
and the remainder.

### Run the example

Python 3 is required.

```bash
python3 hello_world/hello.py
```

Example output:

```text
Enter the numerator: 10
Enter the denominator: 3
The result of 10 divided by 3 is 3.3333333333333335.
The remainder of 10 divided by 3 is 1.
```

### Classes and objects

The [`classes_and_objects`](./classes_and_objects) example demonstrates Python
classes, constructors, object attributes, methods, and object composition.

- [`Robot.py`](./classes_and_objects/Robot.py) defines a robot and the
  `introduceSelf()` method.
- [`Person.py`](./classes_and_objects/Person.py) defines a person who can greet
  and introduce a robot.
- [`main.py`](./classes_and_objects/main.py) creates a `Robot` and a `Person`,
  then calls their methods.

Run the example from the repository root:

```bash
python3 classes_and_objects/main.py
```

Example output:

```text
Hello, I am Jerry
Hello, I am Alice
My robot is Jerry
```
