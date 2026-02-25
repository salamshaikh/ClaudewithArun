
"""Module for processing numeric data."""
def process(data: list[int]) -> list[int]:
    """Return a list of even numbers from data, each doubled.

    Args:
        data: A list of integers to process.

    Returns:
        A list containing each even integer from data multiplied by 2.
    """
    return [i * 2 for i in data if i % 2 == 0]


if __name__ == "__main__":
    sample = [1, 2, 3, 4, 5]
    print(f"Input:  {sample}")
    print(f"Output: {process(sample)}")

print(process["hello"])