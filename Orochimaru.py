#!/bin/bash

# --- Couleurs et Styles ---
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
MAGENTA='\033[0;35m'
CYAN='\033[0;36m'
WHITE='\033[1;37m'
BOLD='\033[1m'
DIM='\033[2m'
BLINK='\033[5m'
RESET='\033[0m'

# --- Fonction de chargement 1% à 100% ---
load_animation() {
    echo -e "\n${CYAN}${BOLD}╔════════════════════════════════════════════╗${RESET}"
    echo -e "${CYAN}${BOLD}║     🔄 INITIALISATION DU SYSTÈME OROCHIMARU  ║${RESET}"
    echo -e "${CYAN}${BOLD}╚════════════════════════════════════════════╝${RESET}\n"
    
    # Barre de progression avec couleurs dégradées
    for i in $(seq 1 100); do
        
        # Changement de couleur selon l'avancement
        if [ $i -le 25 ]; then
            BAR_COLOR=$RED
        elif [ $i -le 50 ]; then
            BAR_COLOR=$YELLOW
        elif [ $i -le 75 ]; then
            BAR_COLOR=$BLUE
        else
            BAR_COLOR=$GREEN
        fi
        
        # Barre de progression visuelle
        BAR=$(printf '#%.0s' $(seq 1 $((i / 2))))
        SPACES=$(printf ' %.0s' $(seq 1 $((50 - i / 2))))
        
        echo -ne "\r${WHITE}[${BAR_COLOR}${BAR}${DIM}${SPACES}${RESET}${WHITE}] ${BOLD}${GREEN}$i%%${RESET}  "
        
        # Délai pour l'effet visuel
        sleep 0.015
    done
    
    echo -e "\n\n${GREEN}${BOLD}✅ CHARGEMENT TERMINÉ AVEC SUCCÈS.${RESET}\n"
    
    # Affichage du texte ASCII Art avec effet d'apparition
    echo -e "${RED}${BOLD}"
    
    # Ligne par ligne avec un petit délai pour l'effet dramatique
    while IFS= read -r line; do
        echo -e "${RED}${BOLD}$line${RESET}"
        sleep 0.05
    done << 'EOF'
       ██╗   ██╗██████╗     ██╗███████╗ ██████╗ ██╗  ██╗       
      ██║   ██║██╔══██╗    ██║██╔════╝██╔═══██╗██║ ██╔╝       
      ██║   ██║██████╔╝    ██║███████╗██║   ██║█████╔╝        
      ╚██╗ ██╔╝██╔══██╗    ██║╚════██║██║   ██║██╔═██╗        
       ╚████╔╝ ██║  ██║    ██║███████║╚██████╔╝██║  ██╗       
        ╚═══╝  ╚═╝  ╚═╝    ╚═╝╚══════╝ ╚═════╝ ╚═╝  ╚═╝       
                                                        
           ██████╗ ██████╗ ███╗   ██╗██████╗ ██████╗        
           ██╔══██╗██╔══██╗████╗  ██║██╔══██╗██╔════╝        
           ██████╔╝██████╔╝██╔██╗ ██║██║  ██║█████╗          
           ██╔═══╝ ██╔══██╗██║╚██╗██║██║  ██║██╔══╝          
           ██║     ██║  ██║██║ ╚████║██████╔╝███████╗        
           ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═══╝╚═════╝ ╚══════╝
EOF
    
    echo -e "${RESET}"
    
    # Texte clignotant dramatique
    echo -e "${RED}${BLINK}${BOLD}        ❖  D E A D   O F F   B Y   O R O C H I M A R U  ❖${RESET}"
    echo ""
    
    # Effet de pause dramatique
    sleep 2
}

# --- Fonction d'en-tête pour le menu ---
print_header() {
    echo -e "${RED}${BOLD}╔══════════════════════════════════════════════════════════╗${RESET}"
    echo -e "${RED}${BOLD}║            🕷️  OROCHIMARU HACK ATOMIQUE v2.0  🕷️           ║${RESET}"
    echo -e "${RED}${BOLD}╠══════════════════════════════════════════════════════════╣${RESET}"
    echo -e "${RED}${BOLD}║${RESET}${YELLOW}        « La vengeance est un plat qui se mange froid »        ${RED}${BOLD}║${RESET}"
    echo -e "${RED}${BOLD}╚══════════════════════════════════════════════════════════╝${RESET}"
}

# --- Effet de frappe pour les textes ---
type_text() {
    local text="$1"
    local color="${2:-$WHITE}"
    local delay="${3:-0.03}"
    
    for ((i=0; i<${#text}; i++)); do
        echo -ne "${color}${text:$i:1}${RESET}"
        sleep $delay
    done
    echo ""
}

# --- Fonction Spam WhatsApp ---
whatsapp_spam() {
    clear
    echo -e "${GREEN}${BOLD}╔════════════════════════════════════════════╗${RESET}"
    echo -e "${GREEN}${BOLD}║        💬  SPAM WHATSAPP MASSIF  💬        ║${RESET}"
    echo -e "${GREEN}${BOLD}╚════════════════════════════════════════════╝${RESET}\n"
    
    type_text "[+] Initialisation du module WhatsApp..." $CYAN
    sleep 0.5
    
    echo -e "\n${YELLOW}⚠️  Ce module nécessite :${RESET}"
    echo -e "  ${WHITE}•${RESET} ${CYAN}Un numéro de téléphone cible${RESET}"
    echo -e "  ${WHITE}•${RESET} ${CYAN}Un message personnalisé${RESET}"
    echo -e "  ${WHITE}•${RESET} ${CYAN}Un nombre d'envois${RESET}"
    echo ""
    
    # Simulation de progression
    echo -e "${MAGENTA}[*] Connexion au service WhatsApp...${RESET}"
    sleep 1
    echo -e "${MAGENTA}[*] Contournement des restrictions...${RESET}"
    sleep 1
    echo -e "${MAGENTA}[*] Envoi des messages en cours...${RESET}\n"
    
    # Barre de progression simulée
    for i in $(seq 1 10); do
        BAR=$(printf '█%.0s' $(seq 1 $i))
        SPACES=$(printf ' ░%.0s' $(seq 1 $((10 - i))))
        echo -ne "\r${GREEN}[${BAR}${SPACES}] ${WHITE}Message $i/10 envoyé${RESET}"
        sleep 0.3
    done
    
    echo -e "\n\n${GREEN}${BOLD}✅ SPAM TERMINÉ AVEC SUCCÈS !${RESET}"
    echo -e "${YELLOW}📊 Statistiques : 10 messages envoyés en 3 secondes${RESET}\n"
    
    read -p "${CYAN}Appuyez sur ENTRÉE pour revenir au menu...${RESET}"
    show_menu
}

# --- Fonction Attaque DDoS ---
ddos_attack() {
    clear
    echo -e "${RED}${BOLD}╔════════════════════════════════════════════╗${RESET}"
    echo -e "${RED}${BOLD}║       💥  ATTAQUE DDoS TORNADE  💥         ║${RESET}"
    echo -e "${RED}${BOLD}╚════════════════════════════════════════════╝${RESET}\n"
    
    type_text "[+] Déploiement du protocole TORNADE..." $RED
    sleep 0.5
    
    echo -e "\n${YELLOW}⚠️  Simulation d'attaque DDoS :${RESET}"
    echo ""
    
    # Compteur de paquets
    PACKET_COUNT=0
    while [ $PACKET_COUNT -lt 30 ]; do
        PACKET_COUNT=$((PACKET_COUNT + 1))
        
        # Couleur aléatoire pour chaque paquet
        RAND_COLOR=$((RANDOM % 6))
        case $RAND_COLOR in
            0) COLOR=$RED ;;
            1) COLOR=$GREEN ;;
            2) COLOR=$YELLOW ;;
            3) COLOR=$BLUE ;;
            4) COLOR=$MAGENTA ;;
            5) COLOR=$CYAN ;;
        esac
        
        # Adresse IP source aléatoire
        IP_SRC="$((RANDOM % 256)).$((RANDOM % 256)).$((RANDOM % 256)).$((RANDOM % 256))"
        
        echo -e "${COLOR}[PAQUET ${PACKET_COUNT}] ${CYAN}SRC:${WHITE}$IP_SRC ${CYAN}→ ${RED}CIBLE: 192.168.1.1 ${CYAN}| PORT: $((RANDOM % 65535))${RESET}"
        sleep 0.1
    done
    
    echo -e "\n${GREEN}${BOLD}✅ ATTAQUE DDoS SIMULÉE AVEC SUCCÈS !${RESET}"
    echo -e "${YELLOW}📊 Statistiques : 30 paquets envoyés en 3 secondes${RESET}\n"
    
    read -p "${CYAN}Appuyez sur ENTRÉE pour revenir au menu...${RESET}"
    show_menu
}

# --- Fonction Terminator Protocol ---
terminator_protocol() {
    clear
    echo -e "${MAGENTA}${BOLD}╔════════════════════════════════════════════╗${RESET}"
    echo -e "${MAGENTA}${BOLD}║     🤖  TERMINATOR PROTOCOL ACTIF  🤖     ║${RESET}"
    echo -e "${MAGENTA}${BOLD}╚════════════════════════════════════════════╝${RESET}\n"
    
    type_text "[⚡] Activation du protocole TERMINATOR..." $MAGENTA
    sleep 0.5
    
    echo ""
    
    # Compte à rebours inverse
    for i in $(seq 10 -1 1); do
        if [ $i -le 3 ]; then
            COLOR=$RED
        elif [ $i -le 6 ]; then
            COLOR=$YELLOW
        else
            COLOR=$GREEN
        fi
        
        echo -ne "\r${COLOR}${BOLD}💀 AUTO-DESTRUCTION DANS : ${WHITE}$i secondes${RESET}   "
        sleep 1
    done
    
    echo -e "\n\n${RED}${BOLD}${BLINK}💥  BOOOOOOM !   💥${RESET}"
    sleep 1
    
    # Effet de particules
    echo -e "\n${YELLOW}🔥${RED}🔥${YELLOW}🔥${RED}🔥${YELLOW}🔥${RED}🔥${YELLOW}🔥${RESET}"
    sleep 0.5
    echo -e "${GREEN}${BOLD}✅ PROTOCOLE TERMINATOR EXÉCUTÉ AVEC SUCCÈS${RESET}"
    echo -e "${CYAN}[!] Système cible neutralisé.${RESET}\n"
    
    read -p "${CYAN}Appuyez sur ENTRÉE pour revenir au menu...${RESET}"
    show_menu
}

# --- Fonction Menu Principal ---
show_menu() {
    clear
    print_header
    echo ""
    
    # Options du menu avec couleurs
    echo -e "  ${BOLD}${GREEN}[1]${RESET} ${CYAN}${RESET} ${WHITE}Spam WhatsApp Massif${RESET}"
    echo -e "      ${DIM}▸ Envoyer des messages en masse${RESET}"
    echo ""
    echo -e "  ${BOLD}${YELLOW}[2]${RESET} ${CYAN}${RESET} ${WHITE}Attaque DDoS Tornade${RESET}"
    echo -e "      ${DIM}▸ Simuler un déni de service distribué${RESET}"
    echo ""
    echo -e "  ${BOLD}${MAGENTA}[3]${RESET} ${CYAN}${RESET} ${WHITE}Terminator Protocol${RESET}"
    echo -e "      ${DIM}▸ Activer le protocole d'auto-destruction${RESET}"
    echo ""
    echo -e "  ${BOLD}${RED}[4]${RESET} ${CYAN}${RESET} ${WHITE}Quitter${RESET}"
    echo -e "      ${DIM}▸ Sortir du programme${RESET}"
    echo ""
    echo -e "${RED}${BOLD}╔════════════════════════════════════════════════╗${RESET}"
    
    echo -e ""
    read -p "  ${CYAN}${BOLD}❖ Choisissez une option [1-4] : ${RESET}" choice

    case $choice in
        1)
            whatsapp_spam
            ;;
        2)
            ddos_attack
            ;;
        3)
            terminator_protocol
            ;;
        4)
            clear
            echo -e "\n${RED}${BOLD}"
            cat << 'EOF2'
    ╔══════════════════════════════════════╗
    ║   👋 Au revoir, maître OROCHIMARU   ║
    ║   « La vengeance attend son heure »  ║
    ╚══════════════════════════════════════╝
EOF2
            echo -e "${RESET}"
            sleep 1.5
            exit 0
            ;;
        *)
            echo -e "\n${YELLOW}${BOLD}⚠️  Option invalide ! Veuillez choisir entre 1 et 4.${RESET}"
            sleep 1.5
            show_menu
            ;;
    esac
}

# --- Fonction d'accueil ---
welcome_screen() {
    clear
    echo -e "${GREEN}${BOLD}"
    echo "  ╔══════════════════════════════════════════╗"
    echo "  ║        BIENVENUE, MAÎTRE OROCHIMARU     ║"
    echo "  ╚══════════════════════════════════════════╝"
    echo -e "${RESET}"
    sleep 1
}

# --- Exécution principale ---
welcome_screen
load_animation
show_menu










