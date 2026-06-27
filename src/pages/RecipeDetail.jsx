import React from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import API from '../api.js';
import LoadingSkeleton from '../components/LoadingSkeleton.jsx';
import Toast from '../components/Toast.jsx';

const RecipeDetail = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [recipe, setRecipe] = React.useState(null);
  const [loading, setLoading] = React.useState(true);
  const [toast, setToast] = React.useState(null);

  React.useEffect(() => {
    const fetchRecipe = async () => {
      try {
        const res = await API.get(`/recipes/${id}`);
        setRecipe(res.data);
      } catch (err) {
        setToast({ msg: 'Failed to load recipe.', type: 'error' });
      } finally {
        setLoading(false);
      }
    };
    fetchRecipe();
  }, [id]);

  if (loading) return <LoadingSkeleton rows={3} />;
  if (!recipe) return <p className="text-center text-slate-500 dark:text-slate-400">Recipe not found.</p>;

  return (
    <div className="space-y-4">
      <button onClick={() => navigate(-1)} className="text-rose-600 hover:underline flex items-center gap-1">
        ← Back
      </button>
      <h2 className="text-3xl font-bold text-slate-900 dark:text-white">{recipe.title}</h2>
      <p className="text-slate-700 dark:text-slate-300">{recipe.description}</p>
      <Toast toast={toast} />
    </div>
  );
};

export default RecipeDetail;