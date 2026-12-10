def clean_name(name):
    return name.strip().lower().replace("-", " ")


def build_labels(names):
    labels = []
    for name in names:
        if clean_name(name) != "":
            labels.append(clean_name(name).title())
    return labels


def run_report(names):
    labels = build_labels(names)
    return len(labels)


names = [f"  Widget-{n % 500}  " for n in range(40000)]
print(run_report(names))
