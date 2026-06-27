import React from 'react';
import API from '../api.js';
import SearchBar from '../components/SearchBar.jsx';
import ListItemCard from '../components/ListItemCard.jsx';
import LoadingSkeleton from '../components/LoadingSkeleton.jsx';
import Toast from '../components/Toast.jsx';

const Favorites = () => {
  const [search, setSearch] = React.useState('');
  const [favorites, setFavorites] = React.useState([
    { id: 1, title: 'Chocolate Cake', subtitle: 'Dessert', amount: '' },
    { id: 2, title: 'Avocado Toast', subtitle: 'Breakfast', amount: '' },
    { id: 3, title: 'Grilled Salmon', subtitle: 'Main Course', amount: '' },
    { id: 4, title: 'Caesar Salad', subtitle: 'Salad', amount: '' },
    { id: 5, title: 'Pancakes', subtitle: 'Breakfast', amount: '' },
  ]);
  const [loading, setLoading] = React.useState(false);
  const [toast, setToast] = React.useState(null);

  const filtered = favorites.filter(f => f.title.toLowerCase().includes(search.toLowerCase()));

  const handleRemove = async id => {
    setLoading(true);
    try {
      await API.delete(`/favorites/${id}`);
      setFavorites(prev => prev.filter(f => f.id !== id));
      setToast({ msg: 'Removed from favorites.', type: 'success' });
    } catch (err) {
      setToast({ msg: 'Failed to remove.', type: 'error' });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-semibold text-slate-900 dark:text-white">Favorites</h2>
      </div>
      <SearchBar value={search} onChange={setSearch} placeholder="Search favorites..." />
      {loading ? (
        <LoadingSkeleton rows={5} />
      ) : (
        <div className="space-y-3">
          {filtered.length === 0 ? (
            <p className="text-center text-slate-500 dark:text-slate-400">No results found.</p>
          ) : (
            filtered.map(f => (
              <div key={f.id} className="flex items-center justify-between">
                <ListItemCard title={f.title} subtitle={f.subtitle} amount={f.amount} />
                <button onClick={() => handleRemove(f.id)} className="ml-2 text-red-600 hover:text-red-800">Remove</button>
              </div>
            ))
          )}
        </div>
      )}
      <Toast toast={toast} />
    </div>
  );
};

export default Favorites;