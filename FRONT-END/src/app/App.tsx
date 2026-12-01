import { getMe } from '../services/auth';
import { useState, useEffect } from 'react';
import { Heart, User, MessageCircle, LogOut, Home, FileCheck } from 'lucide-react';
import { LoginPage } from './components/LoginPage';
import { FeedPage } from './components/FeedPage';
import { ProfilePage } from './components/ProfilePage';
import { ChatPage } from './components/ChatPage';
import { AdoptionRequests } from './components/AdoptionRequests';
import { AnimalDetailsPage } from './components/AnimalDetailsPage';
import { FavoritesPage } from './components/FavoritesPage';
import {
  getFavorites,
  addFavorite,
  removeFavorite,
} from '../services/favorite';
import {
  createAdoption,
  getMyAdoptions,
} from '../services/adoption';

type Page =
  | 'feed'
  | 'profile'
  | 'chat'
  | 'requests'
  | 'animal-details'
  | 'favorites';

export default function App() {
  const [currentUser, setCurrentUser] = useState<any>(null);
  const [currentPage, setCurrentPage] = useState<Page>('feed');
  const [favorites, setFavorites] = useState<any[]>([]);
  const [myAdoptions, setMyAdoptions] = useState<any[]>([]);
  const [chatWith, setChatWith] = useState<string | null>(null);
  const [selectedAnimalId, setSelectedAnimalId] = useState<string | null>(null);

  const interests = favorites.map((favorite) => favorite.animal.id);

  const requestedAnimalIds = myAdoptions
    .filter((adoption) => adoption.status === 'PENDING' || adoption.status === 'APPROVED')
    .map((adoption) => adoption.animal.id);

  useEffect(() => {
    async function loadUser() {
      const token = localStorage.getItem('token');
      if (!token) return;

      try {
        const user = await getMe();
        setCurrentUser(user);
      } catch (error) {
        localStorage.removeItem('token');
        localStorage.removeItem('currentUser');
        console.error(error);
      }
    }
    loadUser();
  }, []);

  useEffect(() => {
    async function loadFavorites() {
      if (!currentUser || currentUser.role !== 'ADOPTER') return;

      try {
        const data = await getFavorites();
        setFavorites(data);
      } catch (error) {
        console.error('Erro ao carregar favoritos:', error);
      }
    }

    loadFavorites();
  }, [currentUser]);

  useEffect(() => {
    async function loadMyAdoptions() {
      if (!currentUser || currentUser.role !== 'ADOPTER') return;

      try {
        const data = await getMyAdoptions();
        setMyAdoptions(data);
      } catch (error) {
        console.error('Erro ao carregar adoções:', error);
      }
    }

    loadMyAdoptions();
  }, [currentUser]);

  const handleLogin = (user: any) => {
    setCurrentUser(user);
    localStorage.setItem('currentUser', JSON.stringify(user));

    const users = JSON.parse(localStorage.getItem('users') || '[]');
    const existingUser = users.find((u: any) => u.email === user.email);
    if (existingUser) {
      setCurrentUser(existingUser);
      localStorage.setItem('currentUser', JSON.stringify(existingUser));
    }
  };

  const handleLogout = () => {
    setCurrentUser(null);
    localStorage.removeItem('token');
    localStorage.removeItem('currentUser');
    setFavorites([]);
    setMyAdoptions([]);
    setCurrentPage('feed');
  };

  const handleInterest = async (animalId: string) => {
    if (currentUser?.role !== 'ADOPTER') return;

    const isFavorited = interests.includes(animalId);

    try {
      if (isFavorited) {
        await removeFavorite(animalId);

        setFavorites((prev) =>
          prev.filter((favorite) => favorite.animal.id !== animalId)
        );
      } else {
        const created = await addFavorite(animalId);

        setFavorites((prev) => [...prev, created]);
      }
    } catch (error) {
      console.error('Erro ao atualizar favorito:', error);
    }
  };

  const handleRemoveFavorite = async (animalId: string) => {
    try {
      await removeFavorite(animalId);

      setFavorites((prev) =>
        prev.filter((favorite) => favorite.animal.id !== animalId)
      );
    } catch (error) {
      console.error('Erro ao remover favorito:', error);
    }
  };

  const handleAdoptionRequest = async (animalId: string) => {
    if (currentUser?.role !== 'ADOPTER') return;

    if (requestedAnimalIds.includes(animalId)) return;

    try {
      const created = await createAdoption(animalId);

      setMyAdoptions((prev) => [...prev, created]);
    } catch (error) {
      console.error('Erro ao solicitar adoção:', error);
      alert('Erro ao enviar solicitação de adoção.');
    }
  };

  // Alteração aplicada: Função handleOpenAnimal organizada
  const handleOpenAnimal = (animalId: string) => {
    console.log("Abrir animal:", animalId);
    setSelectedAnimalId(animalId);
    setCurrentPage("animal-details");
  };

  if (!currentUser) {
    return <LoginPage onLogin={handleLogin} />;
  }

  return (
    <div className="min-h-screen bg-background">
      <nav className="bg-white border-b border-border shadow-sm sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-2 md:px-4">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-2">
              <div className="w-8 h-8 md:w-10 md:h-10 bg-gradient-to-br from-orange-500 to-pink-500 rounded-full flex items-center justify-center">
                <Heart className="w-5 h-5 md:w-6 md:h-6 text-white" fill="white" />
              </div>
              <span className="text-lg md:text-xl bg-gradient-to-r from-orange-600 to-pink-600 bg-clip-text text-transparent">
                AdotaPet
              </span>
            </div>

            <div className="flex items-center gap-1 md:gap-2">
              <button
                onClick={() => setCurrentPage('feed')}
                className={`px-2 md:px-4 py-2 rounded-lg transition-all flex items-center gap-1 md:gap-2 ${
                  currentPage === 'feed'
                    ? 'bg-gradient-to-r from-orange-500 to-pink-500 text-white'
                    : 'hover:bg-secondary'
                }`}
              >
                <Home className="w-5 h-5" />
                <span className="hidden md:inline">Feed</span>
              </button>

              {currentUser.role === 'ADOPTER' && (
                <button
                  onClick={() => setCurrentPage('favorites')}
                  className={`px-2 md:px-4 py-2 rounded-lg transition-all flex items-center gap-1 md:gap-2 ${
                    currentPage === 'favorites'
                      ? 'bg-gradient-to-r from-orange-500 to-pink-500 text-white'
                      : 'hover:bg-secondary'
                  }`}
                >
                  <Heart className="w-5 h-5" />
                  <span className="hidden md:inline">Favoritos</span>
                </button>
              )}

              {currentUser.role === 'NGO' && (
                <button
                  onClick={() => setCurrentPage('requests')}
                  className={`px-2 md:px-4 py-2 rounded-lg transition-all flex items-center gap-1 md:gap-2 ${
                    currentPage === 'requests'
                      ? 'bg-gradient-to-r from-orange-500 to-pink-500 text-white'
                      : 'hover:bg-secondary'
                  }`}
                >
                  <FileCheck className="w-5 h-5" />
                  <span className="hidden lg:inline">Solicitações</span>
                </button>
              )}

              <button
                onClick={() => setCurrentPage('chat')}
                className={`px-2 md:px-4 py-2 rounded-lg transition-all flex items-center gap-1 md:gap-2 ${
                  currentPage === 'chat'
                    ? 'bg-gradient-to-r from-orange-500 to-pink-500 text-white'
                    : 'hover:bg-secondary'
                }`}
              >
                <MessageCircle className="w-5 h-5" />
                <span className="hidden md:inline">Chat</span>
              </button>

              <button
                onClick={() => setCurrentPage('profile')}
                className={`px-2 md:px-4 py-2 rounded-lg transition-all flex items-center gap-1 md:gap-2 ${
                  currentPage === 'profile'
                    ? 'bg-gradient-to-r from-orange-500 to-pink-500 text-white'
                    : 'hover:bg-secondary'
                }`}
              >
                <User className="w-5 h-5" />
                <span className="hidden md:inline">Perfil</span>
              </button>

              <button
                onClick={handleLogout}
                className="px-2 md:px-4 py-2 rounded-lg hover:bg-destructive hover:text-destructive-foreground transition-all flex items-center gap-1 md:gap-2"
              >
                <LogOut className="w-5 h-5" />
                <span className="hidden lg:inline">Sair</span>
              </button>
            </div>
          </div>
        </div>
      </nav>

      <main>
        {currentPage === 'feed' && (
          <FeedPage
            currentUser={currentUser}
            onInterest={handleInterest}
            interests={interests}
            onOpenAnimal={handleOpenAnimal}
            onAdoptionRequest={handleAdoptionRequest}
            requestedAnimalIds={requestedAnimalIds}
          />
        )}
        {currentPage === 'favorites' && currentUser.role === 'ADOPTER' && (
          <FavoritesPage
            favorites={favorites}
            onRemove={handleRemoveFavorite}
          />
        )}
        {currentPage === 'profile' && (
          <ProfilePage currentUser={currentUser} myAdoptions={myAdoptions} />
        )}
        {currentPage === 'chat' && (
          <ChatPage currentUser={currentUser} chatWith={chatWith} />
        )}
        {currentPage === 'requests' && currentUser.role === 'NGO' && (
          <AdoptionRequests
            currentUser={currentUser}
            onOpenChat={(adopterId: string) => {
              setChatWith(adopterId);
              setCurrentPage('chat');
            }}
          />
        )}

      {currentPage === 'animal-details' && selectedAnimalId && (
  <AnimalDetailsPage
    animalId={selectedAnimalId}
    onBack={() => setCurrentPage('feed')}
  />
)}
      </main>
    </div>
  );
}