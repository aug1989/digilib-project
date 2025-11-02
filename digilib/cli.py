from __future__ import annotations
import argparse
from pathlib import Path
from .catalog import Catalog

def cmd_init(args):
    cat = Catalog()
    cat.init_storage()
    print("Repositório inicializado: 'repository/' e 'catalog.json'.")

def cmd_list(args):
    cat = Catalog()
    group = args.group or 'type'
    groups = cat.list_grouped(group_by=group)
    if not groups:
        print("Nenhum documento cadastrado.")
        return
    print(f"Listagem agrupada por {group}:")
    for key, docs in groups.items():
        print(f"\n# {key} ({len(docs)})")
        for d in docs:
            print(f"- id={d['id']} | {d['title']} ({d['year']}) -> {d['relpath']}")

def cmd_add(args):
    cat = Catalog()
    doc = cat.add(Path(args.path), args.title, int(args.year))
    print(f"Adicionado id={doc.id}: {doc.title} ({doc.year}) [{doc.type}] -> {doc.relpath}")

def cmd_rename(args):
    cat = Catalog()
    updated = cat.rename(int(args.id), args.new_title)
    print(f"Renomeado id={updated['id']} para: {updated['title']} -> {updated['relpath']}")

def cmd_remove(args):
    cat = Catalog()
    if not args.force:
        ans = input(f"Confirmar remoção do id={args.id}? (s/N) ").strip().lower()
        if ans != 's':
            print("Operação cancelada.")
            return
    removed = cat.remove(int(args.id))
    print(f"Removido id={removed['id']}: {removed['title']}")

def run_menu():
    while True:
        print("""\n=== Digilib — Menu de Contexto ===
1) Listar por tipo
2) Listar por ano
3) Adicionar documento
4) Renomear documento
5) Remover documento
0) Sair
""")
        choice = input("Selecione uma opção: ").strip()
        try:
            if choice == '1':
                cmd_list(argparse.Namespace(group='type'))
            elif choice == '2':
                cmd_list(argparse.Namespace(group='year'))
            elif choice == '3':
                path = input("Caminho do arquivo: ").strip()
                title = input("Título: ").strip()
                year = int(input("Ano: ").strip())
                cmd_add(argparse.Namespace(path=path, title=title, year=year))
            elif choice == '4':
                doc_id = int(input("ID do documento: ").strip())
                new_title = input("Novo título: ").strip()
                cmd_rename(argparse.Namespace(id=doc_id, new_title=new_title))
            elif choice == '5':
                doc_id = int(input("ID do documento: ").strip())
                confirm = input("Tem certeza? (s/N) ").strip().lower()
                cmd_remove(argparse.Namespace(id=doc_id, force=(confirm=='s')))
            elif choice == '0':
                print("Até logo!")
                break
            else:
                print("Opção inválida.")
        except Exception as e:
            print(f"Erro: {e}")

def build_parser():
    p = argparse.ArgumentParser(prog='digilib', description='Gerenciador de Biblioteca Digital (CLI)')
    sub = p.add_subparsers(dest='cmd')

    p_init = sub.add_parser('init', help='Inicializa repository/ e catalog.json')
    p_init.set_defaults(func=cmd_init)

    p_list = sub.add_parser('list', help='Lista documentos, agrupando por tipo ou ano')
    p_list.add_argument('--group', choices=['type','year'], default='type')
    p_list.set_defaults(func=cmd_list)

    p_add = sub.add_parser('add', help='Adiciona documento ao repositório')
    p_add.add_argument('path', help='Caminho do arquivo de origem')
    p_add.add_argument('--title', required=True, help='Título do documento')
    p_add.add_argument('--year', required=True, type=int, help='Ano de publicação (YYYY)')
    p_add.set_defaults(func=cmd_add)

    p_rename = sub.add_parser('rename', help='Renomeia um documento pelo ID')
    p_rename.add_argument('--id', required=True, type=int, help='ID no catálogo')
    p_rename.add_argument('--new-title', required=True, help='Novo título')
    p_rename.set_defaults(func=cmd_rename)

    p_remove = sub.add_parser('remove', help='Remove um documento pelo ID')
    p_remove.add_argument('--id', required=True, type=int, help='ID no catálogo')
    p_remove.add_argument('-f','--force', action='store_true', help='Não perguntar confirmação')
    p_remove.set_defaults(func=cmd_remove)

    p_menu = sub.add_parser('menu', help='Abre o menu de contexto (interativo)')
    p_menu.set_defaults(func=lambda args: run_menu())

    return p

def main():
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, 'cmd', None):
        parser.print_help()
        return
    args.func(args)
