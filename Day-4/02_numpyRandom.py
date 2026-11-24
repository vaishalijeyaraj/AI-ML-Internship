# ============================================================
# 1. GENERATING RANDOM INTEGERS
# ============================================================

# Example 1: Generate a Random Integer
from numpy import random

x = random.randint(100)

print(x)


# Example 2: Generate a Random Float
from numpy import random

x = random.rand()

print(x)


# ============================================================
# 2. GENERATING RANDOM INTEGER ARRAYS
# ============================================================

# Example 1: Random Integer Array (1-D)
from numpy import random

x = random.randint(100, size=5)

print(x)


# Example 2: Random Integer Array (2-D)
from numpy import random

x = random.randint(100, size=(3, 5))

print(x)


# ============================================================
# 3. GENERATING RANDOM FLOAT ARRAYS
# ============================================================

# Example 1: 1-D Float Array
from numpy import random

x = random.rand(5)

print(x)


# Example 2: 2-D Float Array
from numpy import random

x = random.rand(3, 5)

print(x)


# ============================================================
# 4. GENERATING RANDOM VALUES USING choice()
# ============================================================

# Example 1: Select a Single Random Value
from numpy import random

x = random.choice([3, 5, 7, 9])

print(x)


# Example 2: Generate an Array Using choice()
from numpy import random

x = random.choice(
    [3, 5, 7, 9],
    size=(3, 5)
)

print(x)


# ============================================================
# 5. RANDOM DISTRIBUTION USING PROBABILITY
# ============================================================

# Example 1: Generate a 1-D Array
from numpy import random

x = random.choice(
    [3, 5, 7, 9],
    p=[0.1, 0.3, 0.6, 0.0],
    size=100
)

print(x)


# Example 2: Generate a 2-D Array with 3 Rows and 5 Columns
from numpy import random

x = random.choice(
    [3, 5, 7, 9],
    p=[0.1, 0.3, 0.6, 0.0],
    size=(3, 5)
)

print(x)


# ============================================================
# 6. SHUFFLING NUMPY ARRAYS
# ============================================================

# Example: Using shuffle()
from numpy import random
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

random.shuffle(arr)

print(arr)


# ============================================================
# 7. PERMUTATION OF NUMPY ARRAYS
# ============================================================

# Example: Using permutation()
from numpy import random
import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(random.permutation(arr))


# ============================================================
# 8. VISUALIZING RANDOM DATA DISTRIBUTIONS
# ============================================================

# Example 1: Plotting a Distribution
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot([0, 1, 2, 3, 4, 5])

plt.show()


# Example 2: Plotting a Distribution Using KDE
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(
    [0, 1, 2, 3, 4, 5],
    kind="kde"
)

plt.show()


# ============================================================
# 9. NORMAL DISTRIBUTION
# ============================================================

# Example 1: Normal Distribution Without Specifying Parameters
from numpy import random

x = random.normal(size=(2, 3))

print(x)


# Example 2: Normal Distribution With Custom Mean and Standard Deviation
from numpy import random

x = random.normal(
    loc=1,
    scale=2,
    size=(2, 3)
)

print(x)


# Example 3: Visualizing Normal Distribution Using KDE
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(
    random.normal(size=1000),
    kind="kde"
)

plt.show()


# ============================================================
# 10. BINOMIAL DISTRIBUTION
# ============================================================

# Example 1: Generate Random Values Using Binomial Distribution
from numpy import random

x = random.binomial(
    n=10,
    p=0.5,
    size=10
)

print(x)


# Example 2: Visualizing Binomial Distribution
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(
    random.binomial(
        n=10,
        p=0.5,
        size=1000
    )
)

plt.show()


# ============================================================
# 11. POISSON DISTRIBUTION
# ============================================================

# Example 1: Generate Random Values Using Poisson Distribution
from numpy import random

x = random.poisson(
    lam=2,
    size=10
)

print(x)


# Example 2: Visualizing Poisson Distribution
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(
    random.poisson(
        lam=2,
        size=1000
    )
)

plt.show()