import os
import joblib
import pandas as pd
from django.shortcuts import render
from django.conf import settings

# 1. Tentukan path ke folder ai_models
AI_MODELS_DIR = os.path.join(settings.BASE_DIR, 'ai_models')
path_matrix = os.path.join(AI_MODELS_DIR, 'similarity_matrix.pkl')
path_reference = os.path.join(AI_MODELS_DIR, 'anime_reference.pkl')

# 2. Muat model ke memori (Ini hanya akan dijalankan sekali saat server pertama kali dinyalakan)
print("Memuat AI Models ke memori... Mohon tunggu sebentar.")
similarity_matrix = joblib.load(path_matrix)
df_anime = joblib.load(path_reference)
print("AI Models berhasil dimuat!")

# Pastikan index ter-reset agar sejajar dengan urutan matriks
df_anime = df_anime.reset_index(drop=True)

def home(request):
    search_query = request.GET.get('search', '')
    recommendations = []
    selected_anime = None
    error_msg = None

    if search_query:
        # Cari anime berdasarkan judul (case-insensitive)
        # Asumsi kolom judul di datasetmu bernama 'Name' (sesuaikan jika namanya 'Title' atau 'title')
        matched_anime = df_anime[df_anime['Name'].str.contains(search_query, case=False, na=False)]
        
        if not matched_anime.empty:
            # Ambil anime pertama yang paling relevan dengan ketikan pengguna
            anime_idx = matched_anime.index[0]
            selected_anime = matched_anime.iloc[0].to_dict()

            # Ambil daftar skor kemiripan dari matriks untuk anime tersebut
            sim_scores = list(enumerate(similarity_matrix[anime_idx]))
            
            # Urutkan dari skor tertinggi (abaikan indeks ke-0 karena itu adalah anime itu sendiri)
            sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:6]
            
            # Ambil data lengkap kelima anime rekomendasi tersebut
            for i, score in sim_scores:
                anime_data = df_anime.iloc[i].to_dict()
                anime_data['similarity_score'] = round(score * 100, 2) # Ubah jadi persentase
                recommendations.append(anime_data)
        else:
            error_msg = f"Maaf, anime dengan judul '{search_query}' tidak ditemukan di database."

    context = {
        'selected_anime': selected_anime,
        'recommendations': recommendations,
        'search_query': search_query,
        'error_msg': error_msg
    }
    
    return render(request, 'recommender/home.html', context)