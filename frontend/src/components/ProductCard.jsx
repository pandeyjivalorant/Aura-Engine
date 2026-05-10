/**
 * ProductCard — Glassmorphism product card with match reasoning
 */
import { useState } from 'react';

function getScoreColor(score) {
  if (score >= 80) return 'var(--score-excellent)';
  if (score >= 60) return 'var(--score-good)';
  if (score >= 40) return 'var(--score-fair)';
  return 'var(--score-low)';
}

function getScoreLabel(score) {
  if (score >= 80) return 'Excellent';
  if (score >= 60) return 'Good';
  if (score >= 40) return 'Fair';
  return 'Weak';
}

export default function ProductCard({ product, index }) {
  const [showReasoning, setShowReasoning] = useState(false);

  const scoreColor = getScoreColor(product.match_score);
  const scoreLabel = getScoreLabel(product.match_score);

  return (
    <div
      className="product-card"
      style={{ animationDelay: `${index * 80}ms` }}
    >
      {/* Image area */}
      <div className="card-image">
        {product.image_url ? (
          <img src={product.image_url} alt={product.name} loading="lazy" />
        ) : (
          <div className="card-image-placeholder">
            <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1" opacity="0.3">
              <rect x="3" y="3" width="18" height="18" rx="2" />
              <circle cx="8.5" cy="8.5" r="1.5" />
              <path d="m21 15-5-5L5 21" />
            </svg>
          </div>
        )}

        {/* Match score badge */}
        <div className="score-badge" style={{ '--score-color': scoreColor }}>
          <span className="score-value">{product.match_score}%</span>
          <span className="score-label">{scoreLabel}</span>
        </div>
      </div>

      {/* Card body */}
      <div className="card-body">
        <div className="card-header">
          <h3 className="card-title">{product.name}</h3>
          <span className="card-price">₹{product.price?.toLocaleString()}</span>
        </div>

        <div className="card-meta">
          {product.brand && <span className="meta-item">{product.brand}</span>}
          {product.category && <span className="meta-item">{product.category}</span>}
          {product.gender && product.gender !== 'unisex' && (
            <span className="meta-item">{product.gender}</span>
          )}
        </div>

        {/* Vibe tags */}
        <div className="card-tags">
          {product.vibe_tags?.filter(t => t).slice(0, 4).map((tag, i) => (
            <span key={i} className="vibe-tag">{tag}</span>
          ))}
        </div>

        {/* Aesthetic + Mood */}
        <div className="card-vibes">
          {product.aesthetic && (
            <span className="vibe-chip aesthetic">
              <span className="chip-dot" style={{ background: 'var(--accent-primary)' }}></span>
              {product.aesthetic}
            </span>
          )}
          {product.mood && (
            <span className="vibe-chip mood">
              <span className="chip-dot" style={{ background: 'var(--success)' }}></span>
              {product.mood}
            </span>
          )}
        </div>

        {/* Rating */}
        <div className="card-rating">
          {'★'.repeat(Math.round(product.rating || 0))}
          {'☆'.repeat(5 - Math.round(product.rating || 0))}
          <span className="rating-value">{product.rating?.toFixed(1)}</span>
        </div>

        {/* Reasoning toggle */}
        {product.reasoning && (
          <>
            <button
              className="reasoning-toggle"
              onClick={() => setShowReasoning(!showReasoning)}
              id={`reasoning-toggle-${index}`}
            >
              <svg
                width="14"
                height="14"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                strokeWidth="2"
                className={showReasoning ? 'rotated' : ''}
              >
                <path d="m6 9 6 6 6-6" />
              </svg>
              {showReasoning ? 'Hide' : 'Show'} Reasoning
            </button>

            {showReasoning && (
              <div className="reasoning-panel">
                <p className="reasoning-text">{product.reasoning.reasoning_text}</p>
                {product.reasoning.matching_tags?.length > 0 && (
                  <div className="reasoning-tags">
                    <span className="reasoning-label">Matching:</span>
                    {product.reasoning.matching_tags.map((tag, i) => (
                      <span key={i} className="reasoning-tag">{tag}</span>
                    ))}
                  </div>
                )}
                <div className="reasoning-alignments">
                  <span>Aesthetic: <strong>{product.reasoning.aesthetic_alignment}</strong></span>
                  <span>Mood: <strong>{product.reasoning.mood_alignment}</strong></span>
                </div>
              </div>
            )}
          </>
        )}
      </div>
    </div>
  );
}
