import subprocess, sys
from pathlib import Path

def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=True)

def test_cli_basic(tmp_path):
    cwd = tmp_path
    # create editable install
    run([sys.executable, '-m', 'pip', 'install', '-e', '.'], cwd=Path.cwd())
    # use local CLI via python -m for isolation
    from digilib.cli import cmd_init, cmd_add, cmd_list
    from digilib.catalog import Catalog
    import argparse

    # init
    tmp_catalog = Catalog(catalog_path=cwd/'catalog.json', repo_dir=cwd/'repository')
    tmp_catalog.init_storage()
    assert (cwd/'repository').exists() and (cwd/'catalog.json').exists()

    # add
    src = cwd/'ex.pdf'
    src.write_text('abc', encoding='utf-8')
    cmd_add(argparse.Namespace(path=str(src), title='Teste', year=2023))
    # list
    cmd_list(argparse.Namespace(group='type'))
