import sys
import os
import pandas as pd
import matplotlib.pyplot as plt


def load_data():
    import os
    import pandas as pd


    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    file_path = os.path.join(BASE_DIR, "data", "FAOSTAT_data_7-23-2022.csv")

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"CSV not found at: {file_path}")

    df = pd.read_csv(file_path)


    df_clean = df[["Area", "Element", "Year", "Value"]]


    df_pivot = df_clean.pivot_table(
        index=["Area", "Year"],
        columns="Element",
        values="Value"
    ).reset_index()


    ghana = df_pivot[df_pivot["Area"] == "Ghana"]
    ivory = df_pivot[df_pivot["Area"] == "Côte d'Ivoire"]

    return ghana, ivory


def ghana_scatter_plot(ghana):
    plt.figure(figsize=(8, 5))
    plt.scatter(ghana["Year"], ghana["Yield"], color="blue", alpha=0.7)
    plt.title("Ghana Cocoa Yield Over Time")
    plt.xlabel("Year")
    plt.ylabel("Yield (hg/ha)")
    plt.grid(True)
    plt.show()


def ivory_coast_scatter_plot(ivory):
    plt.figure(figsize=(8, 5))
    plt.scatter(ivory["Year"], ivory["Yield"], color="red", alpha=0.7)
    plt.title("Ivory Coast Cocoa Yield Over Time")
    plt.xlabel("Year")
    plt.ylabel("Yield (hg/ha)")
    plt.grid(True)
    plt.show()


def ghana_bar_plot(ghana):
    plt.figure(figsize=(10, 5))
    plt.bar(ghana["Year"], ghana["Area harvested"], color="blue")
    plt.title("Ghana - Cocoa Area Harvested by Year")
    plt.xlabel("Year")
    plt.ylabel("Area harvested (ha)")
    plt.show()


def ivory_bar_plot(ivory):
    plt.figure(figsize=(10, 5))
    plt.bar(ivory["Year"], ivory["Area harvested"], color="red")
    plt.title("Ivory Coast - Cocoa Area Harvested by Year")
    plt.xlabel("Year")
    plt.ylabel("Area harvested (ha)")
    plt.show()


def single_plot(ghana, ivory):
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))


    axes[0, 0].scatter(ghana["Year"], ghana["Yield"], color="green", alpha=0.7)
    axes[0, 0].set_title("Ghana: Cocoa Yield Over Time")
    axes[0, 0].set_xlabel("Year")
    axes[0, 0].set_ylabel("Yield (hg/ha)")
    axes[0, 0].grid(True)


    axes[0, 1].scatter(ivory["Year"], ivory["Yield"], color="brown", alpha=0.7)
    axes[0, 1].set_title("Ivory Coast: Cocoa Yield Over Time")
    axes[0, 1].set_xlabel("Year")
    axes[0, 1].set_ylabel("Yield (hg/ha)")
    axes[0, 1].grid(True)


    axes[1, 0].bar(ghana["Year"], ghana["Area harvested"], color="green")
    axes[1, 0].set_title("Ghana: Cocoa Area Harvested")
    axes[1, 0].set_xlabel("Year")
    axes[1, 0].set_ylabel("Area harvested (ha)")


    axes[1, 1].bar(ivory["Year"], ivory["Area harvested"], color="brown")
    axes[1, 1].set_title("Ivory Coast: Cocoa Area Harvested")
    axes[1, 1].set_xlabel("Year")
    axes[1, 1].set_ylabel("Area harvested (ha)")


    fig.suptitle("Cocoa Production Over The Years: Ghana vs Ivory Coast",
                 fontsize=16, fontweight="bold")


    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.show()


def main():
    ghana, ivory = load_data()
    ghana_scatter_plot(ghana)
    ivory_coast_scatter_plot(ivory)
    ghana_bar_plot(ghana)
    ivory_bar_plot(ivory)
    single_plot(ghana, ivory)
    return 0


if __name__ == "__main__":
    sys.exit(main())
