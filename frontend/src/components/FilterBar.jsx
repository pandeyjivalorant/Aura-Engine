/**
 * FilterBar — Category, gender, and price filters
 */
import { useState } from 'react';

const CATEGORIES = [
  { value: '', label: 'All Categories' },
  { value: 'dresses', label: 'Dresses' },
  { value: 'shoes', label: 'Shoes' },
  { value: 'bags', label: 'Bags' },
  { value: 'jewelry', label: 'Jewelry' },
  { value: 'tops', label: 'Tops' },
  { value: 'bottoms', label: 'Bottoms' },
  { value: 'outerwear', label: 'Outerwear' },
  { value: 'accessories', label: 'Accessories' },
];

const GENDERS = [
  { value: '', label: 'All' },
  { value: 'women', label: 'Women' },
  { value: 'men', label: 'Men' },
  { value: 'unisex', label: 'Unisex' },
];

export default function FilterBar({ filters, onFiltersChange }) {
  const [isExpanded, setIsExpanded] = useState(false);

  const update = (key, value) => {
    onFiltersChange({ ...filters, [key]: value || undefined });
  };

  const hasActiveFilters = filters.category || filters.gender || filters.max_price;

  const clearFilters = () => {
    onFiltersChange({ category: '', gender: '', max_price: '' });
  };

  return (
    <div className="filter-bar">
      <button
        className={`filter-toggle ${isExpanded ? 'active' : ''}`}
        onClick={() => setIsExpanded(!isExpanded)}
        id="filter-toggle-btn"
      >
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <line x1="4" y1="6" x2="20" y2="6" />
          <line x1="8" y1="12" x2="20" y2="12" />
          <line x1="12" y1="18" x2="20" y2="18" />
        </svg>
        Filters
        {hasActiveFilters && <span className="filter-count">●</span>}
      </button>

      {isExpanded && (
        <div className="filter-controls">
          <div className="filter-group">
            <label className="filter-label" htmlFor="filter-category">Category</label>
            <select
              id="filter-category"
              className="filter-select"
              value={filters.category || ''}
              onChange={(e) => update('category', e.target.value)}
            >
              {CATEGORIES.map((cat) => (
                <option key={cat.value} value={cat.value}>{cat.label}</option>
              ))}
            </select>
          </div>

          <div className="filter-group">
            <label className="filter-label">Gender</label>
            <div className="filter-pills">
              {GENDERS.map((g) => (
                <button
                  key={g.value}
                  className={`filter-pill ${(filters.gender || '') === g.value ? 'active' : ''}`}
                  onClick={() => update('gender', g.value)}
                >
                  {g.label}
                </button>
              ))}
            </div>
          </div>

          <div className="filter-group">
            <label className="filter-label" htmlFor="filter-price">Max Budget</label>
            <div className="price-input-wrapper">
              <span className="price-prefix">₹</span>
              <input
                id="filter-price"
                type="number"
                className="filter-input"
                placeholder="No limit"
                value={filters.max_price || ''}
                onChange={(e) => update('max_price', e.target.value)}
                min="0"
                step="100"
              />
            </div>
          </div>

          {hasActiveFilters && (
            <button className="filter-clear" onClick={clearFilters}>
              Clear all
            </button>
          )}
        </div>
      )}
    </div>
  );
}
