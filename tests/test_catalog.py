import tempfile, os
from pathlib import Path
from digilib.catalog import Catalog

def _mkfile(dirpath: Path, name: str, content: str = 'x'):
    p = dirpath / name
    p.write_text(content, encoding='utf-8')
    return p

def test_add_list_remove_cycle(tmp_path: Path, monkeypatch):
    cwd = tmp_path
    monkeypatch.chdir(cwd)
    (cwd / 'repository').mkdir()
    cat = Catalog(catalog_path=cwd / 'catalog.json', repo_dir=cwd / 'repository')
    cat.init_storage()

    # create sample source file
    src = _mkfile(cwd, 'doc.pdf', 'conteudo')
    doc = cat.add(src, title='Meu Doc', year=2024)
    assert doc.id == 1
    assert Path(cwd / 'repository' / '2024' / 'pdf' / 'Meu Doc.pdf').exists()

    groups = cat.list_grouped('year')
    assert '2024' in groups and len(groups['2024']) == 1

    # rename
    cat.rename(1, 'Novo Título')
    assert Path(cwd / 'repository' / '2024' / 'pdf' / 'Novo Título.pdf').exists()

    # remove
    cat.remove(1)
    assert not Path(cwd / 'repository' / '2024' / 'pdf' / 'Novo Título.pdf').exists()
