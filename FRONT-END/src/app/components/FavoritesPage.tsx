import { Heart, Trash2 } from 'lucide-react';

interface FavoritesPageProps {
  favorites: any[];
  onRemove: (animalId: string) => void;
}

export function FavoritesPage({ favorites, onRemove }: FavoritesPageProps) {
  return (
    <div className="min-h-screen bg-gradient-to-br from-orange-50/50 via-white to-pink-50/50">
      <div className="max-w-4xl mx-auto px-4 py-8">
        <div className="mb-6 md:mb-8">
          <h1 className="text-3xl md:text-4xl mb-2 flex items-center gap-2">
            <Heart className="w-8 h-8 text-pink-500" fill="currentColor" />
            Meus Favoritos
          </h1>
          <p className="text-sm md:text-base text-muted-foreground">
            Animais que você favoritou
          </p>
        </div>

        {favorites.length === 0 && (
          <div className="bg-white rounded-2xl shadow-lg p-12 text-center border border-border">
            <div className="text-6xl mb-4">🐾</div>
            <h3 className="text-xl mb-2">Nenhum favorito ainda</h3>
            <p className="text-muted-foreground">
              Explore o feed e favorite os animais que você gostou
            </p>
          </div>
        )}

        {favorites.length > 0 && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {favorites.map(favorite => {
              const animal = favorite.animal;

              const image =
                animal.images?.find((img: any) => img.isPrimary)?.url ||
                animal.images?.[0]?.url ||
                'https://via.placeholder.com/400x400?text=Sem+Imagem';

              return (
                <div
                  key={favorite.id}
                  className="bg-white rounded-2xl overflow-hidden shadow-lg border border-border"
                >
                  <div className="relative aspect-square">
                    <img
                      src={image}
                      alt={animal.name}
                      className="w-full h-full object-cover"
                    />
                    <button
                      onClick={() => onRemove(animal.id)}
                      className="absolute top-3 right-3 p-3 rounded-full bg-white/90 text-pink-500 hover:bg-pink-500 hover:text-white transition-all backdrop-blur-md"
                      title="Remover dos favoritos"
                    >
                      <Trash2 className="w-5 h-5" />
                    </button>
                  </div>

                  <div className="p-4 space-y-2">
                    <h3 className="text-xl">{animal.name}</h3>
                    <p className="text-sm text-muted-foreground">
                      {animal.breed || 'Sem raça definida'}
                    </p>
                    <div className="flex items-center gap-2 flex-wrap">
                      <span className="px-3 py-1 rounded-full bg-orange-100 text-orange-700 text-xs">
                        {animal.species === 'DOG' && 'Cachorro'}
                        {animal.species === 'CAT' && 'Gato'}
                        {animal.species === 'BIRD' && 'Pássaro'}
                        {animal.species === 'RABBIT' && 'Coelho'}
                        {animal.species === 'OTHER' && 'Outro'}
                      </span>
                      <span className="px-3 py-1 rounded-full bg-blue-100 text-blue-700 text-xs">
                        {animal.status}
                      </span>
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
}