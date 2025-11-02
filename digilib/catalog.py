from __future__ import annotations
from dataclasses import dataclass, asdict
from pathlib import Path
import json
from typing import Dict, List
from datetime import datetime
import shutil

SUPPORTED_EXTS = {'.pdf': 'pdf', '.epub': 'epub', '.txt': 'txt', '.mobi': 'mobi'}

CATALOG_FILE = Path('catalog.json')
REPO_DIR = Path('repository')

@dataclass
class Document:
    id: int
    title: str
    year: int
    type: str   # derived from extension
    relpath: str  # path relative to repo dir
    added_at: str

class Catalog:
    def __init__(self, catalog_path: Path = CATALOG_FILE, repo_dir: Path = REPO_DIR):
        self.catalog_path = Path(catalog_path)
        self.repo_dir = Path(repo_dir)
        self.data: Dict[str, List[Dict]] = {'documents': []}
        if self.catalog_path.exists():
            self._load()

    def init_storage(self) -> None:
        self.repo_dir.mkdir(parents=True, exist_ok=True)
        if not self.catalog_path.exists():
            self._save()

    def _load(self) -> None:
        with open(self.catalog_path, 'r', encoding='utf-8') as f:
            self.data = json.load(f)

    def _save(self) -> None:
        with open(self.catalog_path, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)

    def _next_id(self) -> int:
        docs = self.data.get('documents', [])
        return (max([d['id'] for d in docs]) + 1) if docs else 1

    def _infer_type(self, path: Path) -> str:
        return SUPPORTED_EXTS.get(path.suffix.lower(), path.suffix.lower().strip('.'))

    def add(self, src_path: Path, title: str, year: int) -> Document:
        if not src_path.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {src_path}")
        doc_type = self._infer_type(src_path)
        # destination path: repository/<YEAR>/<TYPE>/<safe_filename>
        safe_name = f"{title}.{src_path.suffix.lstrip('.')}".replace('/', '-').replace('\\', '-')
        dst_dir = self.repo_dir / str(year) / doc_type
        dst_dir.mkdir(parents=True, exist_ok=True)
        dst_path = dst_dir / safe_name
        shutil.copy2(src_path, dst_path)
        doc = Document(
            id=self._next_id(),
            title=title,
            year=year,
            type=doc_type,
            relpath=str(dst_path.relative_to(self.repo_dir)),
            added_at=datetime.utcnow().isoformat(timespec='seconds') + 'Z'
        )
        self.data['documents'].append(asdict(doc))
        self._save()
        return doc

    def list_grouped(self, group_by: str = 'type') -> Dict[str, List[Dict]]:
        if group_by not in ('type', 'year'):
            raise ValueError("group_by deve ser 'type' ou 'year'")
        groups: Dict[str, List[Dict]] = {}
        for d in self.data.get('documents', []):
            key = str(d[group_by])
            groups.setdefault(key, []).append(d)
        return groups

    def find_by_id(self, doc_id: int) -> Dict | None:
        for d in self.data.get('documents', []):
            if d['id'] == doc_id:
                return d
        return None

    def rename(self, doc_id: int, new_title: str) -> Dict:
        d = self.find_by_id(doc_id)
        if not d:
            raise ValueError(f"Documento id={doc_id} não encontrado.")
        old_rel = Path(d['relpath'])
        old_path = self.repo_dir / old_rel
        # change file name on disk
        new_name = f"{new_title}.{old_path.suffix.lstrip('.')}"
        new_path = old_path.with_name(new_name)
        old_path.rename(new_path)
        # update catalog
        d['title'] = new_title
        d['relpath'] = str(new_path.relative_to(self.repo_dir))
        self._save()
        return d

    def remove(self, doc_id: int) -> Dict:
        d = self.find_by_id(doc_id)
        if not d:
            raise ValueError(f"Documento id={doc_id} não encontrado.")
        path = self.repo_dir / d['relpath']
        if path.exists():
            path.unlink()
            # attempt to clean empty parent dirs
            for parent in reversed(path.parents):
                if parent == self.repo_dir: break
                try:
                    parent.rmdir()
                except OSError:
                    break
        self.data['documents'] = [x for x in self.data['documents'] if x['id'] != doc_id]
        self._save()
        return d
