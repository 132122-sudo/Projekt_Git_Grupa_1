import matplotlib.pyplot as plt


def write_report(rows, output_path):
    """Zapisz tabelę raportu do CSV."""
    rows.to_csv(
        output_path,
        columns=["NORAD_CAT_ID", "OBJECT_NAME", "OBJECT_TYPE"],
        index=False,
        encoding="utf-8",
    )


def write_plot(summary, output_path):
    """Zapisz wykres podsumowania do PNG."""
    fig, ax = plt.subplots()
    if summary.empty:
        ax.text(0.5, 0.5, "Brak danych", ha="center", va="center", transform=ax.transAxes)
    else:
        ax.bar(summary["OBJECT_TYPE"], summary["COUNT"])
    ax.set_title("Obiekty według typu")
    ax.set_xlabel("Typ obiektu")
    ax.set_ylabel("Liczba obiektów")
    ax.set_ylim(bottom=0)
    fig.savefig(output_path)
    plt.close(fig)
