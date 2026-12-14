# Laboratoire de cybersécurité (Hyper-V)

Laboratoire personnel pour apprendre les bases de la sécurité offensive et défensive dans un réseau isolé. Tout se fait sur mes propres machines virtuelles, sans cible externe.

## Architecture

| Machine | Rôle | Mémoire | Processeurs | Cartes réseau |
|---|---|---|---|---|
| Kali Linux 2026.3 | Machine d'attaque | 2048 Mo | 2 | LabPrive (interne) + Default Switch (accès Internet) |
| Metasploitable | Cible volontairement vulnérable | 1024 Mo | 8 | LabPrive (interne) uniquement |

- Hyperviseur : Hyper-V (Windows)
- **LabPrive** : commutateur virtuel interne qui isole le laboratoire
- Metasploitable n'a aucun accès à Internet ni à mon réseau domestique.

Adresses IP : Kali (LabPrive) `192.168.100.10`, Metasploitable `192.168.100.20`, réseau `192.168.100.0/24`

```
[Kali] --(LabPrive)-- [Metasploitable]
  |
(Default Switch) -> Internet
```

## Règles de sécurité

- Je n'attaque que les machines de ce laboratoire.
- Metasploitable reste sur LabPrive uniquement.
- Aucun mot de passe réel ni image de VM dans ce dépôt.

## Journal d'avancement

| # | Étape | Outil | Note |
|---|---|---|---|
| 1 | Découverte du réseau et scan des ports | Nmap | [notes/01-nmap.md](notes/01-nmap.md) |

## Ce que j'apprends

`[à compléter au fil des étapes]`
