import streamlit as st
import pandas as pd

# ページ全体のレイアウトを「ワイド」に設定
st.set_page_config(layout="wide", page_title="プロフィール作成アプリ")

st.title("プロフィール作成アプリ")
st.write("サイドバーで情報を入力してください。")

# --- セッションステートを初期化 ---
if 'profiles' not in st.session_state:
    st.session_state.profiles = {}
if 'uploader_key' not in st.session_state:
    st.session_state.uploader_key = 0

# --- サイドバーにプロフィール入力欄を配置 ---
st.sidebar.header("プロフィール入力")
profile_names = list(st.session_state.profiles.keys())
selected_name = None
default_index = 0  # デフォルトでプルダウンリストの0番目を表示

# プロフィール選択ボックスを常に表示
if profile_names:
    st.sidebar.header("登録済みプロフィール")
    # プロフィール登録時に最新のプロフィールが選択されるようにindexを設定
    if 'last_added_name' in st.session_state and st.session_state.last_added_name in profile_names:
        default_index = profile_names.index(st.session_state.last_added_name)
    
    selected_name = st.sidebar.selectbox(
        "表示/編集するプロフィールを選択", 
        profile_names, 
        index=default_index, 
        key='profile_selector'
    )

# 編集モードの切り替え
edit_mode = st.sidebar.checkbox("編集モード", key='edit_mode')

# --- フォーム入力欄 ---
if edit_mode and selected_name:
    # 選択されたプロフィールの情報をフォームに反映
    selected_profile = st.session_state.profiles[selected_name]
    name = st.sidebar.text_input("名前", selected_profile['name'])
    age = st.sidebar.slider("年齢", 18, 60, selected_profile['age'])
    hobbies = st.sidebar.text_area("趣味", selected_profile['hobbies'])
    uploaded_file = st.sidebar.file_uploader("プロフィール画像をアップロード", type=["jpg", "jpeg", "png"], key=st.session_state.uploader_key)
else:
    # 新規作成モード
    name = st.sidebar.text_input("名前", "山田 太郎")
    age = st.sidebar.slider("年齢", 18, 60, 30)
    hobbies = st.sidebar.text_area("趣味", "読書, 映画鑑賞, 散歩")
    uploaded_file = st.sidebar.file_uploader("プロフィール画像をアップロード", type=["jpg", "jpeg", "png"], key=st.session_state.uploader_key)


# プロフィール登録/更新ボタン
if st.sidebar.button("プロフィールを登録" if not edit_mode else "プロフィールを更新"):
    if name:
        # 編集モードで名前が変更された場合の処理
        if edit_mode and selected_name != name:
            # 元の名前のプロフィールを削除
            del st.session_state.profiles[selected_name]
        
        # 新しい名前でプロフィールを登録/更新
        st.session_state.profiles[name] = {
            "name": name,
            "age": age,
            "hobbies": hobbies,
            "image": uploaded_file.getvalue() if uploaded_file else st.session_state.profiles.get(name, {}).get('image')
        }
        st.sidebar.success(f"{name}さんのプロフィールを登録/更新しました！")
        # 新しく登録された名前をセッションステートに保存
        st.session_state.last_added_name = name
        # アップローダーをリセットするためにキーを更新
        st.session_state.uploader_key += 1
        st.rerun() # プルダウンリストを更新するために再度rerun
    else:
        st.sidebar.warning("名前を入力してください。")


# --- メイン画面にプロフィール情報を表示 ---
profile_names_after_rerun = list(st.session_state.profiles.keys())
if profile_names_after_rerun and selected_name:
    # 選択されたプロフィールを表示
    display_profile = st.session_state.profiles[selected_name]

    if display_profile:
        st.header(f"{display_profile['name']}さんのプロフィール")
        
        if display_profile['image']:
            st.image(display_profile['image'], use_container_width=True)
        else:
            st.image("https://placehold.co/300x300/6A5ACD/FFFFFF?text=Profile+Image")
        
        st.markdown("---")
        st.subheader("基本情報")
        st.write(f"**名前**: {display_profile['name']}")
        st.write(f"**年齢**: {display_profile['age']}歳")
        st.subheader("趣味")
        hobby_list = [h.strip() for h in display_profile['hobbies'].split(",")]
        if hobby_list:
            st.write(pd.DataFrame({"趣味": hobby_list}))

else:
    st.header("プロフィールが登録されていません")
    st.write("サイドバーから新しいプロフィールを登録してください。")

st.markdown("---")
st.info("このアプリはStreamlitで作成されました。")
