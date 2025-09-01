
import streamlit as st
import random
import time

# Initialize session state
if 'player' not in st.session_state:
    st.session_state.player = {
        'name': 'Hero',
        'level': 1,
        'xp': 0,
        'xp_to_next': 100,
        'hp': 100,
        'max_hp': 100,
        'attack': 10,
        'defense': 5,
        'quests_completed': 0
    }

if 'enemy' not in st.session_state:
    st.session_state.enemy = {}

if 'battle_log' not in st.session_state:
    st.session_state.battle_log = []

if 'quest_stage' not in st.session_state:
    st.session_state.quest_stage = 0

# Quest storyline
quests = [
    "A shadow looms over the village. Defeat the goblin scout!",
    "The villagers speak of a beast in the forest. Investigate and defeat the forest wolf!",
    "A dark mage threatens the kingdom. Confront and defeat the mage!"
]

# Enemy generator
def generate_enemy(stage):
    enemies = [
        {'name': 'Goblin Scout', 'hp': 50, 'attack': 8, 'defense': 3, 'xp_reward': 50},
        {'name': 'Forest Wolf', 'hp': 80, 'attack': 12, 'defense': 5, 'xp_reward': 75},
        {'name': 'Dark Mage', 'hp': 120, 'attack': 15, 'defense': 8, 'xp_reward': 100}
    ]
    return enemies[stage]

# Level up function
def level_up():
    st.session_state.player['level'] += 1
    st.session_state.player['xp'] = 0
    st.session_state.player['xp_to_next'] += 50
    st.session_state.player['max_hp'] += 20
    st.session_state.player['hp'] = st.session_state.player['max_hp']
    st.session_state.player['attack'] += 5
    st.session_state.player['defense'] += 2
    st.success(f"You leveled up to Level {st.session_state.player['level']}!")

# Battle function
def battle_turn(action):
    player = st.session_state.player
    enemy = st.session_state.enemy

    if action == 'Attack':
        damage = max(player['attack'] - enemy['defense'], 1)
        enemy['hp'] -= damage
        st.session_state.battle_log.append(f"You attack the {enemy['name']} for {damage} damage.")
    elif action == 'Defend':
        player['defense'] += 3
        st.session_state.battle_log.append("You brace for the next attack, increasing defense.")

    if enemy['hp'] > 0:
        damage = max(enemy['attack'] - player['defense'], 1)
        player['hp'] -= damage
        st.session_state.battle_log.append(f"The {enemy['name']} attacks you for {damage} damage.")
        if action == 'Defend':
            player['defense'] -= 3

    if enemy['hp'] <= 0:
        st.session_state.battle_log.append(f"You defeated the {enemy['name']}!")
        player['xp'] += enemy['xp_reward']
        st.session_state.quest_stage += 1
        st.session_state.player['quests_completed'] += 1
        if player['xp'] >= player['xp_to_next']:
            level_up()
        st.session_state.enemy = {}

    if player['hp'] <= 0:
        st.session_state.battle_log.append("You have been defeated. Game Over.")
        st.session_state.player['hp'] = 0

# UI
st.title("⚔️ Streamlit Mini RPG")

player = st.session_state.player

st.sidebar.header("🧙 Player Stats")
st.sidebar.write(f"**Name:** {player['name']}")
st.sidebar.write(f"**Level:** {player['level']}")
st.sidebar.write(f"**XP:** {player['xp']} / {player['xp_to_next']}")
st.sidebar.write(f"**HP:** {player['hp']} / {player['max_hp']}")
st.sidebar.write(f"**Attack:** {player['attack']}")
st.sidebar.write(f"**Defense:** {player['defense']}")
st.sidebar.write(f"**Quests Completed:** {player['quests_completed']}")

if st.session_state.quest_stage < len(quests):
    st.subheader(f"🗺️ Quest {st.session_state.quest_stage + 1}")
    st.write(quests[st.session_state.quest_stage])

    if not st.session_state.enemy:
        if st.button("Start Encounter"):
            st.session_state.enemy = generate_enemy(st.session_state.quest_stage)
            st.session_state.battle_log = []

    if st.session_state.enemy:
        enemy = st.session_state.enemy
        st.write(f"**Enemy:** {enemy['name']}")
        st.write(f"**HP:** {enemy['hp']}")
        action = st.radio("Choose your action:", ['Attack', 'Defend'])
        if st.button("Execute Turn"):
            battle_turn(action)

        st.subheader("📜 Battle Log")
        for log in st.session_state.battle_log:
            st.write(log)
else:
    st.success("🎉 You have completed all quests! The kingdom is safe.")
