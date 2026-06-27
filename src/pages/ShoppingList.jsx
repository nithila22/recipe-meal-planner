import React from 'react';
import API from '../api.js';
import SearchBar from '../components/SearchBar.jsx';
import ListItemCard from '../components/ListItemCard.jsx';
import LoadingSkeleton from '../components/LoadingSkeleton.jsx';
import Toast from '../components/Toast.jsx';
import { Plus } from 'lucide-react';

const ShoppingList = () => {
  const [search, setSearch] = React.useState('');
  const [lists, setLists] = React.useState([
    { id: 1, title: 'Grocery Run', subtitle: 'Food · Jun 22', amount: '-$47.80' },
    { id: 2, title: 'Weekend BBQ', subtitle: 'Meat · Jul 01', amount: '-$62.15' },
    { id: 3, title: 'Vegan Supplies', subtitle: 'Vegan · Jul 08', amount: '-$38.40' },
    { id: 4, title: 'Snack Pack', subtitle: 'Snacks · Jul 15', amount: '-$22.90' },
    { id: 5, title: 'Holiday Gifts', subtitle: 'Gifts · Dec 20', amount: '-$120.00' },
  ]);
  const [loading, setLoading] = React.useState(false);
  const [toast, setToast] = React.useState(null);

  const filtered = lists.filter(l => l.title.toLowerCase().includes(search.toLowerCase()));

  const handleDelete = async id => {
    setLoading(true);
    try {
      await API.delete(`/shopping_lists/${id}`);
      setLists(prev => prev.filter(l => l.id !== id));
      setToast({ msg: 'Shopping list deleted.', type: 'success' });
    } catch (err) {
      setToast({ msg: 'Failed to delete.', type: 'error' });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-semibold text-slate-900 dark:text-white">Shopping Lists</h2>
        <button className="btn-primary flex items-center gap-1.5">
          <Plus size={16} /> Add List
        </button>
      </div>
      <SearchBar value={search} onChange={setSearch} placeholder="Search lists..." />
      {loading ? (
        <LoadingSkeleton rows={5} />
      ) : (
        <div className="space-y-3">
          {filtered.length === 0 ? (
            <p className="text-center text-slate-500 dark:text-slate-400">No results found.</p>
          ) : (
            filtered.map(l => (
              <div key={l.id} className="flex items-center justify-between">
                <ListItemCard title={l.title} subtitle={l.subtitle} amount={l.amount} />
                <button onClick={() => handleDelete(l.id)} className="ml-2 text-red-600 hover:text-red-800">Delete</button>
              </div>
            ))
          )}
        </div>
      )}
      <Toast toast={toast} />
    </div>
  );
};

export default ShoppingList;