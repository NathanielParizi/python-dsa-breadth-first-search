# Breadth-first search in Python

Visit the reachable vertices of an adjacency-list graph in breadth-first order.

## Worked test case

```python
import unittest
from solution import breadth_first

class Example(unittest.TestCase):
    def test_example(self):
        self.assertEqual(breadth_first([[1, 2], [3], [3], [0]], 0), [0, 1, 2, 3])
```

## Big O complexity

O(V + E) time and O(V + E) auxiliary space for reachable vertices and edges, since a vertex can be queued more than once.

## Run the tests

```sh
python3 -m unittest -v
```
