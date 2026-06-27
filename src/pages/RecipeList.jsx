import React from 'react';
import { Link } from 'react-router-dom';
import API from '../api.js';
import SearchBar from '../components/SearchBar.jsx';
import ListItemCard from '../components/ListItemCard.jsx';
import LoadingSkeleton from '../components/LoadingSkeleton.jsx';
import Toast from '../components/Toast.jsx';
import { Plus } from 'lucide-react';

const RecipeList = () => {
  const [search, setSearch] = React.useState('');
  const [recipes, setRecipes] = React.useState([
    { id: 1, title: 'Spaghetti Bolognese', subtitle: 'Italian', amount: '' },
    { id: 2, title: 'Chicken Curry', subtitle: 'Indian', amount: '' },
    { id: 3, title: 'Sushi Roll', subtitle: 'Japanese', amount: '' },
    { id: 4, title: 'Tacos', subtitle: 'Mexican', amount: '' },
    { id: 5, title: 'Greek Salad', subtitle: 'Greek', amount: '' },
  ]);
  const [loading, setLoading] = React.useState(false);
  const [toast, setToast] = React.useState(null);

  const filtered = recipes.filter(r => r.title.toLowerCase().includes(search.toLowerCase()));

  const handleDelete = async id => {
    setLoading(true);
    try {
      await API.delete(`/recipes/${id}`);
      setRecipes(prev => prev.filter(r => r.id !== id));
      setToast({ msg: 'Recipe deleted.', type: 'success' });
    } catch (err) {
      setToast({ msg: 'Failed to delete.', type: 'error' });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-semibold text-slate-900 dark:text-white">Recipes</h2>
        <Link to="/recipes/new" className="btn-primary flex items-center gap-1.5">
          <Plus size={16} /> Add Recipe
        </Link>
      </div>
      <SearchBar value={search} onChange={setSearch} placeholder="Search recipes..." />
      {loading ? (
        <LoadingSkeleton rows={5} />
      ) : (
        <div className="space-y-3">
          {filtered.length === 0 ? (
            <p className="text-center text-slate-500 dark:text-slate-400">No results found.</p>
          ) : (
            filtered.map(r => (
              <div key={r.id} className="flex items-center justify-between">
                <Link to={`/recipes/${r.id}`} className="flex-1">
                  <ListItemCard title={r.title} subtitle={r.subtitle} amount={r.amount} />
                </Link>
                <button onClick={() => handleDelete(r.id)} className="ml-2 text-red-600 hover:text-red-800">
                  Delete
                </button>
              </div>
            ))
          )}
        </div>
      )}
      <Toast toast={toast} />
    </div>
  );
};

export default RecipeList;