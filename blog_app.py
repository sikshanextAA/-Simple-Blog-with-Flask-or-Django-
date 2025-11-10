# blog_app.py

import streamlit as st

# --- Page Configuration ---
st.set_page_config(page_title="My Python Blog", page_icon="📝", layout="centered")

# --- Session State for Storing Posts ---
# This acts as our simple in-memory "database".
# The data will reset if you stop and restart the app.
if 'posts' not in st.session_state:
    st.session_state.posts = {
        1: {'title': 'Welcome to My Streamlit Blog!', 'content': 'This is my first post. Streamlit makes it easy to build apps with just Python.'},
        2: {'title': 'How Streamlit Works', 'content': 'Streamlit runs a script from top to bottom on every interaction, using session_state to remember variables.'}
    }
    st.session_state.next_id = 3


# --- "Page" Functions ---

def show_home_page():
    """Displays the list of all blog posts."""
    st.title("My Python Blog 📝")
    st.write("Welcome! Here are the latest posts.")
    
    # "Create New Post" button that links to the 'new' page
    st.link_button("Create New Post", url="?page=new", type="primary")
    
    st.divider()
    
    # Display each post with a title that is a link to its detail page
    for post_id, post_data in reversed(list(st.session_state.posts.items())):
        with st.container(border=True):
            st.subheader(post_data['title'])
            # Create a link to the detail page using query parameters
            st.link_button("Read More →", url=f"?post_id={post_id}")


def show_post_detail(post_id):
    """Displays a single blog post."""
    post = st.session_state.posts.get(post_id)
    
    if post:
        st.title(post['title'])
        st.write(post['content'])
    else:
        st.error("Post not found!")
    
    # "Back to Home" button that links to the main page
    st.link_button("← Back to Home", url="/")


def show_new_post_form():
    """Displays a form to create a new blog post."""
    st.title("Create a New Post")
    
    with st.form("new_post_form"):
        title = st.text_input("Title")
        content = st.text_area("Content")
        submitted = st.form_submit_button("Create Post")
        
        if submitted:
            if title and content:
                # Add the new post to our "database"
                new_id = st.session_state.next_id
                st.session_state.posts[new_id] = {'title': title, 'content': content}
                st.session_state.next_id += 1
                
                st.success("Post created successfully!")
                st.write("Click below to go back to the home page.")
            else:
                st.error("Please fill in both the title and content.")

    st.link_button("← Back to Home", url="/")


# --- Main App Router ---
# This part reads the URL to decide which "page" to show.

# Get the query parameters from the URL
params = st.query_params

if 'post_id' in params:
    # If the URL is like "...?post_id=1", show the detail page
    try:
        post_id_to_show = int(params['post_id'])
        show_post_detail(post_id_to_show)
    except (ValueError, KeyError):
        st.error("Invalid post ID.")
        show_home_page()
        
elif 'page' in params and params['page'] == 'new':
    # If the URL is like "...?page=new", show the new post form
    show_new_post_form()
    
else:
    # Otherwise, show the home page
    show_home_page()