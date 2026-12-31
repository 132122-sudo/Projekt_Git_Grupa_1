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
    raise NotImplementedError
