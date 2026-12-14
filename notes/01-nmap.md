# Étape 1 : découverte et scan de ports avec Nmap

**Date :** 2026-12-14
**Cible :** Metasploitable, `192.168.100.20` (réseau isolé LabPrive)
**Machine d'attaque :** Kali, `192.168.100.10`

## Objectif
Découvrir quels ports et services sont ouverts sur la cible, et identifier les versions des logiciels.

## Commandes utilisées
| Commande | Rôle |
|---|---|
| `nmap 192.168.100.20` | Scan des 1000 ports TCP les plus courants |
| `nmap -sV 192.168.100.20` | Même scan + détection du service et de sa version (`-sV`) |
| `sudo ifconfig eth0 192.168.100.20 netmask 255.255.255.0 up` | (sur Metasploitable) assigner l'IP à l'interface |

## Résultats
- Hôte actif, latence ~8 ms. 977 ports fermés, **23 ports ouverts** (une machine normale en a 2 ou 3).
- Services notables et versions détectées :

| Port | Service | Version | Pourquoi c'est préoccupant |
|---|---|---|---|
| 21 | FTP | vsftpd 2.3.4 | Version connue pour avoir une porte dérobée (CVE-2011-2523) |
| 23 | Telnet | Linux telnetd | Tout circule en clair, y compris les mots de passe |
| 445 | SMB | Samba 3.X - 4.X | Partage de fichiers, historique de nombreuses failles |
| 1524 | bindshell | Metasploitable root shell | Un accès administrateur sans mot de passe |
| 6667 | IRC | UnrealIRCd | Version connue pour une porte dérobée |
| 3306 | MySQL | 5.0.51a | Base de données très ancienne exposée au réseau |
| 5900 | VNC | protocole 3.3 | Bureau à distance, authentification faible |

(Liste complète des 23 ports : voir les captures de la session du 2026-12-14.)

## Erreurs rencontrées et solutions
1. **`nmap` sans cible** : « 0 hosts scanned ». Il faut toujours donner une IP ou un réseau.
2. **Mauvaise IP sur Metasploitable** : les pings échouaient. Correction avec `ifconfig` (temporaire, perdue au redémarrage). Pour la rendre permanente : modifier `/etc/network/interfaces` (`iface eth0 inet static`, adresse, masque) puis redémarrer le service réseau. *(À confirmer : permanence vérifiée après redémarrage.)*

## Ce que j'ai retenu
- Un scan Nmap dresse l'inventaire de la surface d'attaque : chaque port ouvert est une porte d'entrée possible.
- `-sV` est essentiel : la version permet de chercher les vulnérabilités connues (CVE).
- Un service ancien ou non chiffré (Telnet, FTP, vieux MySQL) est un risque en entreprise aussi.

## Prochaine étape
Étape 2 : capturer et analyser le trafic avec Wireshark.
