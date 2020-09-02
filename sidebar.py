import pathlib
import yaml


def collect_files_hierarchy(here):
    fh = {}
    for f in here.rglob("*"):
        rel = f.relative_to(here)
        parts = rel.parts
        if rel.name[0] == "_" or parts[0][0] == ".":
            continue

        c = fh
        for p in parts[:-1]:
            c = c[p]
        if rel.is_dir():
            c[parts[-1]] = {}
        else:
            try:
                c["_"] += [rel]
            except KeyError:
                c["_"] = [rel]

    return fh


def rel_path_to_entry(rel_path):
    """
        build a sidebar entry from a relative path

        Parameters
        ----------
        rel_path : str
            path relative to wiki root folder

    """
    name = rel_path.name
    stem = rel_path.stem.replace("-", " ")
    # url = f"./{rel_path.parent / rel_path.stem}"
    url = f"./{rel_path.stem}"

    return f"- [{stem}]({url})"


def sort_file_hierarchy(d, priority_rules):
    def priority(key):
        try:
            key = key.name if isinstance(key, pathlib.Path) else key
            return priority_rules[key]
        except KeyError:
            return 0

    if isinstance(d, list):
        new_d = sorted(d, key=lambda item: priority(item), reverse=True)
    else:
        new_d = {
            k: v
            for k, v in sorted(
                d.items(), key=lambda item: priority(item[0]), reverse=True
            )
        }

        for name, content in d.items():
            new_d[name] = sort_file_hierarchy(content, priority_rules)

    return new_d


def dump_file_hierarchy(fh, sidebar_file, level=0, *, exclude=[]):
    for name, content in fh.items():
        if name == "_":
            for entry in content:
                if entry.name in exclude:
                    continue
                sidebar_file.write("  " * level + rel_path_to_entry(entry) + "\n")
        else:
            if name in exclude:
                continue

            sidebar_file.write("  " * level + f"- {name}\n")
            dump_file_hierarchy(content, sidebar_file, level + 1, exclude=exclude)


if __name__ == "__main__":
    here = pathlib.Path(__file__).resolve().parent
    d = collect_files_hierarchy(here)

    with open(here / "sidebar" / "priority.yaml") as f:
        priority_rules = yaml.safe_load(f)

    d = sort_file_hierarchy(d, priority_rules)

    with open(here / "sidebar" / "exclude.yaml") as f:
        exclude = yaml.safe_load(f)
    with open(here / "_Sidebar.md", "w") as f:
        dump_file_hierarchy(d, f, exclude=exclude)
