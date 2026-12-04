import nbformat
from nbclient import NotebookClient

path = "/mnt/d/pytest/exp01/anaconda_projects/20244080205_李宇春_hw05.ipynb"
nb = nbformat.read(path, as_version=4)
client = NotebookClient(
    nb,
    timeout=600,
    kernel_name="python3",
    resources={"metadata": {"path": "/mnt/d/pytest/exp01/anaconda_projects"}},
)
client.execute()
nbformat.write(nb, path)
errs = sum(1 for c in nb.cells if c.cell_type == "code" for o in c.get("outputs", []) if o.output_type == "error")
print("EXECUTED OK, error cells:", errs)
