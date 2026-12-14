#!/usr/bin/env python3
"""Scanner de ports TCP simple pour mon laboratoire (Kali -> Metasploitable).

Usage : python3 scan_ports.py 192.168.100.20 --ports 1-1024
À utiliser seulement sur les machines de mon laboratoire.
"""
import argparse
import socket
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime


def lire_ports(texte):
    debut, _, fin = texte.partition("-")
    return range(int(debut), int(fin or debut) + 1)


def tester_port(cible, port, delai):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(delai)
        if s.connect_ex((cible, port)) != 0:
            return None
        try:
            s.sendall(b"\r\n")
            banniere = s.recv(100).decode(errors="ignore").strip()
        except OSError:
            banniere = ""
        return port, banniere


def main():
    p = argparse.ArgumentParser(description="Scanner de ports TCP")
    p.add_argument("cible", help="adresse IP de la cible")
    p.add_argument("--ports", default="1-1024", help="ex. 1-1024 ou 80")
    p.add_argument("--delai", type=float, default=0.5, help="secondes par port")
    p.add_argument("--sortie", help="fichier où enregistrer les résultats")
    a = p.parse_args()

    ports = lire_ports(a.ports)
    with ThreadPoolExecutor(max_workers=100) as pool:
        resultats = pool.map(lambda x: tester_port(a.cible, x, a.delai), ports)
        ouverts = sorted(r for r in resultats if r)

    lignes = [f"Scan de {a.cible} ({a.ports}) le {datetime.now():%Y-%m-%d %H:%M}"]
    lignes += [f"{port}/tcp ouvert  {banniere}" for port, banniere in ouverts]
    lignes.append(f"{len(ouverts)} port(s) ouvert(s)")
    texte = "\n".join(lignes)
    print(texte)
    if a.sortie:
        with open(a.sortie, "w", encoding="utf-8") as f:
            f.write(texte + "\n")


if __name__ == "__main__":
    main()
