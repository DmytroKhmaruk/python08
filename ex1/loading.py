import importlib.util
import importlib.metadata


def check_dependency(name: str) -> bool:
    if importlib.util.find_spec(name) is not None:
        version = importlib.metadata.version(name)

        if name == "pandas":
            message = "Data manipulation"
        elif name == "numpy":
            message = "Numerical computation"
        elif name == "matplotlib":
            message = "Visualization"

        print(f"[OK] {name} ({version}) - {message} ready")
        return True
    else:
        print(f"[MISSING] {name}")
        print(" Install dependencies with pip: pip install -r "
              "requirements.txt\n  and than again: python3 loading.py")
        print(" or install dependencies with Poetry: poetry install\n"
              "  and than: poetry run python loading.py")
        return False


def main() -> None:
    print("\nLOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")

    pandas_c = check_dependency("pandas")
    numpy_c = check_dependency("numpy")
    matplotlib_c = check_dependency("matplotlib")
    if not (pandas_c and numpy_c and matplotlib_c):
        return

    import numpy
    data = numpy.random.randint(0, 100, 1000)
    print("Analyzing Matrix data...")
    print(f"Processing {len(data)} data points...")

    import pandas
    df = pandas.DataFrame({"value": data})

    import matplotlib.pyplot
    print("Generating visualization...\n")
    matplotlib.pyplot.hist(df['value'])
    matplotlib.pyplot.title("Matrix Data Distribution")
    matplotlib.pyplot.xlabel("Value")
    matplotlib.pyplot.ylabel("Frequency")
    matplotlib.pyplot.savefig("matrix_analysis.png")

    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":
    main()
