import streamlit as st
import random

st.set_page_config(page_title="Memory Game", layout="centered")
st.title('🎮 Memory Matching Game')
st.write("Find all the matching pairs!")

# Initialize session state
if 'words' not in st.session_state:
    st.session_state.words = []
    st.session_state.guessed = []
    st.session_state.matched = 0
    st.session_state.attempts = 0
    st.session_state.first_pick = None
    st.session_state.second_pick = None
    st.session_state.game_over = False
    st.session_state.show_feedback = False
    st.session_state.feedback_text = ""

def initialize_game():
    """Initialize a new game"""
    words = ['apple', 'bee', 'car', 'deer', 'eagle', 'flower']
    words2 = words * 2
    random.shuffle(words2)
    
    st.session_state.words = words2
    st.session_state.guessed = []
    st.session_state.matched = 0
    st.session_state.attempts = 0
    st.session_state.first_pick = None
    st.session_state.second_pick = None
    st.session_state.game_over = False
    st.session_state.show_feedback = False

def check_match(pos1, pos2):
    """Check if two positions match"""
    if st.session_state.words[pos1] == st.session_state.words[pos2]:
        st.session_state.guessed.append(pos1)
        st.session_state.guessed.append(pos2)
        st.session_state.matched += 1
        st.session_state.feedback_text = "✅ Match found!"
        return True
    else:
        st.session_state.feedback_text = "❌ No match! Try again."
        return False

# Game controls
col1, col2 = st.columns(2)
with col1:
    if st.button("🎯 New Game", key="new_game"):
        initialize_game()
        st.rerun()

with col2:
    if st.button("🔄 Reset", key="reset"):
        st.session_state.clear()
        st.rerun()

# Initialize game on first load
if not st.session_state.words:
    initialize_game()

# Display game stats
st.divider()
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Matches Found", f"{st.session_state.matched}/6")
with col2:
    st.metric("Attempts", st.session_state.attempts)
with col3:
    remaining = 6 - st.session_state.matched
    st.metric("Remaining", remaining)

st.divider()

# Display game board
st.write("### Select two cards:")
cols = st.columns(4)
for i in range(len(st.session_state.words)):
    with cols[i % 4]:
        # Determine button label
        if i in st.session_state.guessed:
            label = f"✓ {st.session_state.words[i]}"
            disabled = True
        elif i == st.session_state.first_pick or i == st.session_state.second_pick:
            label = st.session_state.words[i]
            disabled = True
        else:
            label = "❓"
            disabled = False
        
        # Button for each card
        if st.button(label, key=f"card_{i}", disabled=disabled, use_container_width=True):
            if st.session_state.first_pick is None:
                st.session_state.first_pick = i
                st.rerun()
            elif st.session_state.second_pick is None and i != st.session_state.first_pick:
                st.session_state.second_pick = i
                st.session_state.attempts += 1
                
                # Check if they match
                if check_match(st.session_state.first_pick, st.session_state.second_pick):
                    st.session_state.first_pick = None
                    st.session_state.second_pick = None
                    
                    # Check if game is won
                    if st.session_state.matched == 6:
                        st.session_state.game_over = True
                else:
                    st.session_state.show_feedback = True
                
                st.rerun()

# Display feedback
if st.session_state.show_feedback and st.session_state.second_pick is not None:
    st.info(st.session_state.feedback_text)
    
    if st.button("Continue", key="continue_btn"):
        st.session_state.first_pick = None
        st.session_state.second_pick = None
        st.session_state.show_feedback = False
        st.rerun()

# Display win message
if st.session_state.game_over:
    st.success(f"🎉 Congratulations! You won in {st.session_state.attempts} attempts!")
    st.balloons()


