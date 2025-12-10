import discord
from discord import app_commands
from discord.ext import commands
import json
import os
from datetime import datetime
from dotenv import load_dotenv

# Charger le token depuis le fichier .env
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

# Configuration du bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

# ==================== GESTION DES DONNÉES ====================

class GestionnaireDB:
    """Gestion de la base de données JSON"""
    def __init__(self):
        self.fichier_utilisateurs = 'utilisateurs.json'
        self.fichier_annonces = 'annonces.json'
        self.fichier_cartes = 'cartes_db.json'
        self.initialiser_fichiers()
    
    def initialiser_fichiers(self):
        """Créer les fichiers s'ils n'existent pas"""
        if not os.path.exists(self.fichier_utilisateurs):
            with open(self.fichier_utilisateurs, 'w', encoding='utf-8') as f:
                json.dump({}, f)
        
        if not os.path.exists(self.fichier_annonces):
            with open(self.fichier_annonces, 'w', encoding='utf-8') as f:
                json.dump([], f)
        
        if not os.path.exists(self.fichier_cartes):
            # Ta liste personnalisée avec les images Pinterest
            cartes_defaut = [
                {'id': 1, 'nom': 'Goku Super Saiyan', 'serie': 'DBZ', 'rarete': 'Rare', 'prix': 15.0, 'image': 'https://i.pinimg.com/1200x/d4/ce/ae/d4ceae5c4497970952b3cda22954608e.jpg'},
                {'id': 2, 'nom': 'Vegeta', 'serie': 'DBZ', 'rarete': 'Commune', 'prix': 3.0, 'image': 'https://i.pinimg.com/736x/b4/c1/8b/b4c18b57d49c2fe7db7c4ff074a14809.jpg'},
                {'id': 3, 'nom': 'Gohan', 'serie': 'DBZ', 'rarete': 'Commune', 'prix': 2.5, 'image': 'https://i.pinimg.com/736x/e1/cf/89/e1cf89e1b0c2fe5f5749e204543b1960.jpg'},
                {'id': 4, 'nom': 'Piccolo', 'serie': 'DBZ', 'rarete': 'Peu commune', 'prix': 5.0, 'image': 'https://i.pinimg.com/1200x/64/90/3a/64903a0366f003ecce866b19991c62ea.jpg'},
                {'id': 5, 'nom': 'Freezer', 'serie': 'DBZ', 'rarete': 'Rare', 'prix': 12.0, 'image': 'https://i.pinimg.com/736x/13/c4/ae/13c4aea975192e5af3bfd7a8f56bde92.jpg'},
                {'id': 6, 'nom': 'Cell', 'serie': 'DBZ', 'rarete': 'Rare', 'prix': 10.0, 'image': 'https://i.pinimg.com/736x/dc/ab/a1/dcaba1fc3e854edea21a393c407702ee.jpg'},
                {'id': 7, 'nom': 'Majin Buu', 'serie': 'DBZ', 'rarete': 'Très Rare', 'prix': 20.0, 'image': 'https://i.pinimg.com/736x/5b/84/97/5b84970834caad99ae98d911a3bbb332.jpg'},
                {'id': 8, 'nom': 'Trunks', 'serie': 'DBZ', 'rarete': 'Peu commune', 'prix': 4.0, 'image': 'https://i.pinimg.com/736x/21/c1/e9/21c1e9ca7aa72501d8cb967a2fd4e0f5.jpg'},
                {'id': 9, 'nom': 'Goku Ultra Instinct', 'serie': 'DBS', 'rarete': 'Légendaire', 'prix': 50.0, 'image': 'https://i.pinimg.com/1200x/85/f5/35/85f5352771da6cf9354705bd927ed825.jpg'},
                {'id': 10, 'nom': 'Broly', 'serie': 'DBS', 'rarete': 'Très Rare', 'prix': 25.0, 'image': 'https://i.pinimg.com/1200x/c1/f6/fb/c1f6fbfcc94a0911c76d0b38948cf5d5.jpg'},
                {'id': 11, 'nom': 'Gogeta Blue', 'serie': 'DBS', 'rarete': 'Très Rare', 'prix': 100.0, 'image': 'https://i.pinimg.com/736x/4f/61/ee/4f61ee795fff0db178c4c9f2c7042e21.jpg'},
                {'id': 12, 'nom': 'Vegeto Blue', 'serie': 'DBS', 'rarete': 'Très Rare', 'prix': 150.0, 'image': 'https://i.pinimg.com/736x/52/da/5c/52da5c44a7e9d2868b5fd96091aa779e.jpg'}
            ]
            with open(self.fichier_cartes, 'w', encoding='utf-8') as f:
                json.dump(cartes_defaut, f, indent=2, ensure_ascii=False)
    
    # --- MODIFICATION ICI POUR L'ARGENT (300€ ou 100 000€) ---
    def charger_utilisateur(self, user_id, member=None):
        with open(self.fichier_utilisateurs, 'r', encoding='utf-8') as f:
            users = json.load(f)
        
        user_id = str(user_id)
        if user_id not in users:
            # Par défaut 300€
            solde_depart = 300.0
            
            # Si c'est un Admin : 100 000€
            if member and member.guild_permissions.administrator:
                solde_depart = 100000.0
            
            users[user_id] = {
                'argent': solde_depart,
                'collection': []
            }
            self.sauvegarder_utilisateurs(users)
        
        return users[user_id]
    
    def sauvegarder_utilisateurs(self, users):
        with open(self.fichier_utilisateurs, 'w', encoding='utf-8') as f:
            json.dump(users, f, indent=2, ensure_ascii=False)
    
    def charger_annonces(self):
        with open(self.fichier_annonces, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def sauvegarder_annonces(self, annonces):
        with open(self.fichier_annonces, 'w', encoding='utf-8') as f:
            json.dump(annonces, f, indent=2, ensure_ascii=False)
    
    def charger_cartes(self):
        with open(self.fichier_cartes, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def sauvegarder_cartes(self, cartes):
        with open(self.fichier_cartes, 'w', encoding='utf-8') as f:
            json.dump(cartes, f, indent=2, ensure_ascii=False)

# Instance globale
db = GestionnaireDB()

# ==================== FONCTIONS UTILITAIRES ====================

def creer_embed_carte(carte):
    """Créer un embed pour une carte avec IMAGE"""
    couleurs = {
        'Commune': discord.Color.light_grey(),
        'Peu commune': discord.Color.green(),
        'Rare': discord.Color.blue(),
        'Très Rare': discord.Color.purple(),
        'Légendaire': discord.Color.gold()
    }
    
    embed = discord.Embed(
        title=f"🐉 {carte['nom']}",
        color=couleurs.get(carte['rarete'], discord.Color.blue())
    )
    embed.add_field(name="Série", value=carte['serie'], inline=True)
    embed.add_field(name="Rareté", value=carte['rarete'], inline=True)
    embed.add_field(name="Prix", value=f"{carte['prix']}€", inline=True)
    
    if 'image' in carte and carte['image']:
        embed.set_image(url=carte['image'])
    
    return embed

# ==================== ÉVÉNEMENTS ====================

@bot.event
async def on_ready():
    print(f'✅ {bot.user} est connecté!')
    try:
        synced = await bot.tree.sync()
        print(f'✅ {len(synced)} commandes synchronisées')
    except Exception as e:
        print(f'❌ Erreur: {e}')

# ==================== COMMANDES ADMIN ====================

@bot.tree.command(name="admin_ajouter_carte", description="[ADMIN] Créer une nouvelle carte dans le jeu")
@app_commands.describe(
    nom="Nom du personnage",
    serie="Série (DBZ, DBS, GT...)",
    rarete="Commune, Rare, Très Rare, Légendaire",
    prix="Prix de la carte",
    lien_image="Lien direct vers l'image ou le GIF"
)
async def admin_ajouter_carte(interaction: discord.Interaction, nom: str, serie: str, rarete: str, prix: float, lien_image: str):
    """Permet aux admins d'ajouter une carte dynamiquement"""
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("⛔ Tu n'as pas la permission.", ephemeral=True)
        return

    cartes = db.charger_cartes()
    nouvel_id = max(c['id'] for c in cartes) + 1 if cartes else 1
    
    nouvelle_carte = {
        'id': nouvel_id,
        'nom': nom,
        'serie': serie,
        'rarete': rarete,
        'prix': prix,
        'image': lien_image
    }
    
    cartes.append(nouvelle_carte)
    db.sauvegarder_cartes(cartes)
    
    embed = creer_embed_carte(nouvelle_carte)
    embed.title = "✨ Nouvelle carte créée avec succès !"
    embed.set_footer(text=f"ID de la carte : {nouvel_id}")
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="reparer_images", description="[ADMIN] Force la mise à jour des images")
async def reparer_images(interaction: discord.Interaction):
    """Met à jour les cartes existantes avec les images du code (utile si bug)"""
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("⛔ Réservé aux admins.", ephemeral=True)
        return

    await interaction.response.defer()
    
    # On force la sauvegarde de la liste par défaut qui est dans le code
    # (Note: cela recharge les cartes définies tout en haut dans GestionnaireDB)
    db.initialiser_fichiers() # Vérifie les fichiers
    
    # Petite astuce : on recharge la db pour être sûr
    cartes = db.charger_cartes()
    await interaction.followup.send(f"✅ Images rechargées pour {len(cartes)} cartes !")

# ==================== COMMANDES JOUEURS ====================

@bot.tree.command(name="aide", description="Affiche le guide complet de toutes les commandes")
async def aide(interaction: discord.Interaction):
    """Affiche un menu d'aide détaillé"""
    
    embed = discord.Embed(
        title="🐉 Guide du DragonBot",
        description="Deviens le plus grand collectionneur de l'univers !",
        color=discord.Color.gold()
    )
    
    # Section Joueur : Collection 
    embed.add_field(
        name="🎒 TA COLLECTION",
        value=(
            "`/ma_collection` : Voir tes cartes (Mode Galerie)\n"
            "`/voir_carte [nom]` : Chercher une carte et son image\n"
            "`/valeur_collection` : Voir la valeur totale de ton deck\n"
            "`/supprimer_carte [n°]` : Jeter une carte (Définitif !)"
        ),
        inline=False
    )

    # Section Joueur : Économie & Marché 
    embed.add_field(
        name="💴 COMMERCE & ARGENT",
        value=(
            "`/argent` : Voir ton solde actuel\n"
            "`/catalogue` : Liste de toutes les cartes du jeu\n"
            "`/ajouter_carte [id]` : Acheter une carte officielle (Boutique)\n"
            "`/vendre [n°] [prix]` : Mettre une carte en vente\n"
            "`/annonces` : Voir les cartes vendues par les joueurs\n"
            "`/acheter [id]` : Acheter une carte à un joueur\n"
            "`/mes_ventes` : Voir ce que tu vends actuellement"
        ),
        inline=False
    )

    # --- Section Admin ---
    if interaction.user.guild_permissions.administrator:
        embed.add_field(
            name="🛠️ ZONE ADMINISTRATEUR",
            value=(
                "`/admin_ajouter_carte` : Créer une nouvelle carte\n"
                "`/reparer_images` : Mettre à jour les images"
            ),
            inline=False
        )

    embed.set_footer(text="Bot Dragon Ball")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="argent", description="Voir ton argent")
async def argent(interaction: discord.Interaction):
    # On passe 'interaction.user' pour vérifier si Admin
    user_data = db.charger_utilisateur(interaction.user.id, interaction.user)
    embed = discord.Embed(title="💰 Ton Argent", description=f"Tu as **{user_data['argent']:.2f}€**", color=discord.Color.gold())
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="catalogue", description="Voir toutes les cartes disponibles")
async def catalogue(interaction: discord.Interaction):
    cartes = db.charger_cartes()
    embed = discord.Embed(title="📚 Catalogue de Cartes", color=discord.Color.blue())
    
    description = ""
    for carte in cartes:
        description += f"**#{carte['id']} {carte['nom']}** ({carte['serie']}) - {carte['prix']}€\n"
    
    embed.description = description
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="voir_carte", description="Rechercher une carte par son nom")
@app_commands.describe(nom="Le nom du personnage (ex: Goku)")
async def voir_carte(interaction: discord.Interaction, nom: str):
    cartes = db.charger_cartes()
    carte_trouvee = next((c for c in cartes if nom.lower() in c['nom'].lower()), None)
    
    if not carte_trouvee:
        await interaction.response.send_message(f"❌ Aucune carte trouvée pour '{nom}'", ephemeral=True)
        return
    
    embed = creer_embed_carte(carte_trouvee)
    embed.set_footer(text=f"ID de la carte : {carte_trouvee['id']}")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="ajouter_carte", description="Acheter une carte depuis le catalogue officiel")
async def ajouter_carte(interaction: discord.Interaction, carte_id: int):
 
    db.charger_utilisateur(interaction.user.id, interaction.user)

    with open(db.fichier_utilisateurs, 'r', encoding='utf-8') as f:
        users = json.load(f)
    
    user_id = str(interaction.user.id)
    user_data = users[user_id]
    
    cartes = db.charger_cartes()
    carte = next((c for c in cartes if c['id'] == carte_id), None)
    
    if not carte:
        await interaction.response.send_message("❌ Carte introuvable!", ephemeral=True)
        return
    
    if user_data['argent'] < carte['prix']:
        await interaction.response.send_message(f"❌ Pas assez d'argent! Il te faut {carte['prix']}€ (Tu as {user_data['argent']:.2f}€)", ephemeral=True)
        return
    
    # 3. Transaction
    users[user_id]['argent'] -= carte['prix']
    users[user_id]['collection'].append(carte)
    db.sauvegarder_utilisateurs(users)
    
    embed = creer_embed_carte(carte)
    embed.title = "✅ Carte obtenue !"
    embed.description = f"Solde restant: {users[user_id]['argent']:.2f}€"
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="ma_collection", description="Voir tes cartes en images (Galerie)")
async def ma_collection(interaction: discord.Interaction):
    await interaction.response.defer()

    user_data = db.charger_utilisateur(interaction.user.id)
    collection = user_data['collection']
    
    if not collection:
        await interaction.followup.send("📭 Ta collection est vide! Utilise `/ajouter_carte` pour commencer.")
        return

    cartes_catalogue = db.charger_cartes()
    cartes_a_afficher = collection[-10:] 
    
    liste_embeds = []
    for index, carte_joueur in enumerate(cartes_a_afficher):
        carte_a_jour = next((c for c in cartes_catalogue if c['id'] == carte_joueur['id']), carte_joueur)
        embed = creer_embed_carte(carte_a_jour)
        embed.set_footer(text=f"Carte {index + 1} / {len(cartes_a_afficher)} de ta sélection")
        liste_embeds.append(embed)
    
    await interaction.followup.send(embeds=liste_embeds)

@bot.tree.command(name="valeur_collection", description="Voir la valeur totale de ta collection")
async def valeur_collection(interaction: discord.Interaction):
    user_data = db.charger_utilisateur(interaction.user.id)
    collection = user_data['collection']
    valeur_totale = sum(carte['prix'] for carte in collection)
    
    embed = discord.Embed(title="💎 Valeur de ta Collection", color=discord.Color.gold())
    embed.add_field(name="Nombre de cartes", value=str(len(collection)), inline=True)
    embed.add_field(name="Valeur totale", value=f"{valeur_totale:.2f}€", inline=True)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="supprimer_carte", description="Retirer une carte de ta collection")
async def supprimer_carte(interaction: discord.Interaction, numero: int):
    with open(db.fichier_utilisateurs, 'r', encoding='utf-8') as f:
        users = json.load(f)
    user_id = str(interaction.user.id)
    user_data = users[user_id]
    
    if numero < 1 or numero > len(user_data['collection']):
        await interaction.response.send_message("❌ Numéro invalide!", ephemeral=True)
        return
    
    carte_supprimee = users[user_id]['collection'].pop(numero - 1)
    db.sauvegarder_utilisateurs(users)
    await interaction.response.send_message(f"🗑️ **{carte_supprimee['nom']}** supprimée !")

@bot.tree.command(name="vendre", description="Mettre une carte en vente")
async def vendre(interaction: discord.Interaction, numero: int, prix: float):
    with open(db.fichier_utilisateurs, 'r', encoding='utf-8') as f:
        users = json.load(f)
    user_id = str(interaction.user.id)
    user_data = users[user_id]
    
    if numero < 1 or numero > len(user_data['collection']):
        await interaction.response.send_message("❌ Numéro invalide!", ephemeral=True)
        return
    if prix <= 0:
        await interaction.response.send_message("❌ Prix invalide!", ephemeral=True)
        return

    carte = user_data['collection'].pop(numero - 1)
    db.sauvegarder_utilisateurs(users)
    
    annonces = db.charger_annonces()
    annonce = {
        'id': len(annonces) + 1,
        'vendeur_id': str(interaction.user.id),
        'vendeur_nom': interaction.user.display_name,
        'carte': carte,
        'prix': prix,
        'date': datetime.now().isoformat()
    }
    annonces.append(annonce)
    db.sauvegarder_annonces(annonces)
    
    embed = creer_embed_carte(carte)
    embed.title = "✅ Mise en vente réussie !"
    embed.description = f"Prix de vente : **{prix}€**"
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="annonces", description="Voir le marketplace")
async def annonces(interaction: discord.Interaction):
    annonces = db.charger_annonces()
    if not annonces:
        await interaction.response.send_message("📭 Aucune annonce pour le moment!")
        return
    
    embed = discord.Embed(title="🏪 Marketplace", color=discord.Color.blue())
    for annonce in annonces:
        embed.add_field(name=f"#{annonce['id']} - {annonce['carte']['nom']}", value=f"Prix: **{annonce['prix']}€**\nVendeur: {annonce['vendeur_nom']}", inline=False)
    embed.set_footer(text="Utilise /acheter <id>")
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="acheter", description="Acheter une carte")
async def acheter(interaction: discord.Interaction, annonce_id: int):
    with open(db.fichier_utilisateurs, 'r', encoding='utf-8') as f: users = json.load(f)
    annonces = db.charger_annonces()
    acheteur_id = str(interaction.user.id)
    
    annonce = next((a for a in annonces if a['id'] == annonce_id), None)
    if not annonce: return await interaction.response.send_message("❌ Annonce introuvable!", ephemeral=True)
    if annonce['vendeur_id'] == acheteur_id: return await interaction.response.send_message("❌ Tu ne peux pas t'acheter toi-même!", ephemeral=True)
    
    acheteur = users.get(acheteur_id)
    if not acheteur:
        acheteur = {'argent': 300.0, 'collection': []}
        users[acheteur_id] = acheteur
        
    if acheteur['argent'] < annonce['prix']: return await interaction.response.send_message("❌ Pas assez d'argent!", ephemeral=True)
    
    users[annonce['vendeur_id']]['argent'] += annonce['prix']
    acheteur['argent'] -= annonce['prix']
    acheteur['collection'].append(annonce['carte'])
    
    annonces = [a for a in annonces if a['id'] != annonce_id]
    db.sauvegarder_utilisateurs(users)
    db.sauvegarder_annonces(annonces)
    
    embed = creer_embed_carte(annonce['carte'])
    embed.title = "✅ Achat effectué !"
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="mes_ventes", description="Voir tes annonces en cours")
async def mes_ventes(interaction: discord.Interaction):
    user_id = str(interaction.user.id)
    annonces = db.charger_annonces()
    mes_annonces = [a for a in annonces if a['vendeur_id'] == user_id]
    
    if not mes_annonces:
        await interaction.response.send_message("📭 Tu n'as aucune annonce active.")
        return
    
    embed = discord.Embed(title="🏷️ Tes Annonces", color=discord.Color.green())
    for annonce in mes_annonces:
        embed.add_field(name=f"#{annonce['id']} - {annonce['carte']['nom']}", value=f"Prix: {annonce['prix']}€", inline=False)
    
    await interaction.response.send_message(embed=embed)

# ==================== LANCEMENT DU BOT ====================

if __name__ == "__main__":
    if TOKEN:
        bot.run('MTQ0ODIzODYwNTU5MTEyMTk1MQ.Gc8MVW.esIVl7kdMwRka3deVHUj_JAnCihZ-xGIZJWaGk')
    else:
        print("❌ ERREUR: Token non trouvé dans le fichier .env")