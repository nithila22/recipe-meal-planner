import React from 'react';
import API from '../api.js';
import SearchBar from '../components/SearchBar.jsx';
import ListItemCard from '../components/ListItemCard.jsx';
import LoadingSkeleton from '../components/LoadingSkeleton.jsx';
import Toast from '../components/Toast.jsx';
import { Plus } from 'lucide-react';

const MealPlan = () => {
  const [search, setSearch] = React.useState('');
  const [plans, setPlans] = React.useState([
    { id: 1, title: 'Week 1 Plan', subtitle: 'Starts 2023-09-04', amount: '' },
    { id: 2, title: 'Week 2 Plan', subtitle: 'Starts 2023-09-11', amount: '' },
    { id: 3, title: 'Vegan Week', subtitle: 'Starts 2023-09-18', amount: '' },
    { id: 4, title: 'Low Carb', subtitle: 'Starts 2023-09-25', amount: '' },
    { id: 5, title: 'Family Feast', subtitle: 'Starts 2023-10-02', amount: '' },
  ]);
  const [loading, setLoading] = React.useState(false);
  const [toast, setToast] = React.useState(null);

  const filtered = plans.filter(p => p.title.toLowerCase().includes(search.toLowerCase()));

  const handleDelete = async id => {
    setLoading(true);
    try {
      await API.delete(`/meal_plans/${id}`);
      setPlans(prev => prev.filter(p => p.id !== id));
      setToast({ msg: 'Meal plan deleted.', type: 'success' });
    } catch (err) {
      setToast({ msg: 'Failed to delete.', type: 'error' });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-semibold text-slate-900 dark:text-white">Meal Plans</h2>
        <button className="btn-primary flex items-center gap-1.5">
          <Plus size={16} /> Add Plan
        </button>
      </div>
      <SearchBar value={search} onChange={setSearch} placeholder="Search plans..." />
      {loading ? (
        <LoadingSkeleton rows={5} />
      ) : (
        <div className="space-y-3">
          {filtered.length === 0 ? (
            <p className="text-center text-slate-500 dark:text-slate-400">No results found.</p>
          ) : (
            filtered.map(p => (
              <div key={p.id} className="flex items-center justify-between">
                <ListItemCard title={p.title} subtitle={p.subtitle} amount={p.amount} />
                <button onClick={() => handleDelete(p.id)} className="ml-2 text-red-600 hover:text-red-800">Delete</button>
              </div>
            ))
          )}
        </div>
      )}
      <Toast toast={toast} />
    </div>
  );
};

export default MealPlan;