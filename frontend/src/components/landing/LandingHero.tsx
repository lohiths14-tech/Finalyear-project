import { useReducedMotion, motion } from 'framer-motion';
import { ArrowDown, ArrowRight, ScanLine } from 'lucide-react';

interface LandingHeroProps {
  onEnterFarmer: () => void;
  onEnterExpert: () => void;
}

export default function LandingHero({ onEnterFarmer, onEnterExpert }: LandingHeroProps) {
  const shouldReduceMotion = Boolean(useReducedMotion());
  const interactionMotion = shouldReduceMotion ? undefined : { scale: 1.02 };
  const pressMotion = shouldReduceMotion ? undefined : { scale: 0.985 };

  return (
    <section className="landing-hero" aria-labelledby="landing-title">
      <motion.img
        className="landing-hero__image"
        src="/images/rice-field-1312.webp"
        srcSet="/images/rice-field-680.webp 680w, /images/rice-field-1312.webp 1312w"
        sizes="100vw"
        alt="Morning light over rows of young rice growing in a green paddy"
        fetchPriority="high"
        initial={shouldReduceMotion ? false : { opacity: 0.84, scale: 1.035 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: shouldReduceMotion ? 0 : 1.1, ease: 'easeOut' }}
      />
      <div className="landing-hero__shade" aria-hidden="true" />
      <motion.div
        className="landing-hero__content"
        initial={shouldReduceMotion ? false : { opacity: 0, y: 16 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: shouldReduceMotion ? 0 : 0.68, ease: 'easeOut' }}
      >
        <h1 id="landing-title">Crop health,<br />in focus.</h1>
        <p className="landing-hero__description">
          Scan a rice leaf for signs of disease, or use a field photo to see where crops may need a closer look.
        </p>
        <div className="landing-hero__actions">
          <motion.button
            className="landing-button landing-button--primary"
            type="button"
            onClick={onEnterFarmer}
            whileHover={interactionMotion}
            whileTap={pressMotion}
          >
            Start a crop scan <ScanLine size={16} aria-hidden="true" />
          </motion.button>
          <motion.button
            className="landing-button landing-button--quiet"
            type="button"
            onClick={onEnterExpert}
            whileHover={interactionMotion}
            whileTap={pressMotion}
          >
            Expert dashboard <ArrowRight size={15} aria-hidden="true" />
          </motion.button>
        </div>
      </motion.div>
      <div className="landing-hero__caption">
        <span className="landing-hero__caption-line" aria-hidden="true" />
        <span>Rice field · illustrative imagery</span>
      </div>
      <a className="landing-hero__scroll" href="#platform" aria-label="Scroll to platform overview">
        <span>Scroll to explore</span><ArrowDown size={14} aria-hidden="true" />
      </a>
    </section>
  );
}
