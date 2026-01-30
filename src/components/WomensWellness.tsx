import { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  ArrowLeft,
  Heart,
  Calendar,
  Moon,
  Flower2,
  Baby,
  Shield,
  CheckCircle2,
  Info,
  Sparkles,
  Activity,
  Leaf,
  ChevronRight
} from 'lucide-react';
import { useNavigate } from 'react-router-dom';

const features = [
  {
    id: 'cycle',
    icon: Calendar,
    label: 'Cycle Tracking',
    desc: 'Period prediction & symptom logging',
    color: 'from-pink-400 to-rose-400',
    content: {
      title: 'Ayurvedic Cycle Wisdom',
      phases: [
        { name: 'Menstrual (Vata Phase)', diet: 'Warm, grounding foods, ginger tea', lifestyle: 'Rest, gentle stretching' },
        { name: 'Follicular (Kapha Phase)', diet: 'Light, spicy, stimulating foods', lifestyle: 'Active exercise, new projects' },
        { name: 'Ovulatory/Luteal (Pitta Phase)', diet: 'Cooling foods, leafy greens', lifestyle: 'Moderate activity, cooling breathwork' }
      ]
    }
  },
  {
    id: 'pcos',
    icon: Flower2,
    label: 'PCOS/PCOD Support',
    desc: 'Natural management protocols',
    color: 'from-purple-400 to-pink-400',
    content: {
      title: 'Hormonal Balance (Artava Kshaya)',
      herbs: ['Shatavari', 'Kanchanar Guggulu', 'Spearmint Tea'],
      lifestyle: ['Seed cycling', 'Early morning sun exposure', 'Castor oil packs']
    }
  },
  {
    id: 'pregnancy',
    icon: Baby,
    label: 'Pregnancy Care',
    desc: 'Trimester-wise Ayurvedic guidance',
    color: 'from-amber-400 to-orange-400',
    content: {
      title: 'Garbhini Paricharya',
      trimesters: [
        { name: 'Trimester 1', focus: 'Stability & Nourishment', key: 'Milk with Ghee' },
        { name: 'Trimester 2', focus: 'Growth & Vitality', key: 'Iron-rich foods, Ashwagandha' },
        { name: 'Trimester 3', focus: 'Preparation & Ease', key: 'Oil massage, gentle yoga' }
      ]
    }
  },
  {
    id: 'menopause',
    icon: Moon,
    label: 'Menopause Guide',
    desc: 'Natural transition support',
    color: 'from-indigo-400 to-purple-400',
    content: {
      title: 'The Golden Transition',
      focus: 'Vata Management',
      tips: ['Abhyanga (Self-massage)', 'Ashwagandha for sleep', 'Hydration and cooling herbs']
    }
  },
];

const WomensWellness = () => {
  const navigate = useNavigate();
  const [activeFeature, setActiveFeature] = useState<string | null>(null);

  const selectedFeature = features.find(f => f.id === activeFeature);

  if (activeFeature && selectedFeature) {
    return (
      <motion.div
        initial={{ opacity: 0, x: 20 }}
        animate={{ opacity: 1, x: 0 }}
        className="w-full space-y-8"
      >
        <button
          onClick={() => setActiveFeature(null)}
          className="flex items-center gap-2 text-muted-foreground hover:text-foreground transition-colors group"
        >
          <ArrowLeft className="w-5 h-5 group-hover:-translate-x-1 transition-transform" />
          <span>Back to Wellness Suite</span>
        </button>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          <div className="lg:col-span-2 space-y-6">
            <div className={`p-8 rounded-3xl bg-gradient-to-br ${selectedFeature.color} text-white shadow-xl relative overflow-hidden`}>
              <div className="absolute top-0 right-0 p-4 opacity-20">
                <selectedFeature.icon className="w-32 h-32" />
              </div>
              <div className="relative z-10">
                <h1 className="text-4xl font-display mb-2">{selectedFeature.label}</h1>
                <p className="text-white/80 text-lg italic">{selectedFeature.content.title}</p>
              </div>
            </div>

            <div className="glass-card p-8 rounded-3xl">
              <h3 className="text-xl font-display mb-6 flex items-center gap-2">
                <Sparkles className="w-5 h-5 text-sacred-gold" />
                Recommended Protocols
              </h3>

              <div className="space-y-4">
                {selectedFeature.id === 'cycle' && selectedFeature.content.phases?.map((p: any) => (
                  <div key={p.name} className="p-5 rounded-2xl bg-secondary/20 border border-border/50">
                    <h4 className="font-bold text-primary mb-2">{p.name}</h4>
                    <div className="grid grid-cols-2 gap-4 text-sm mt-3">
                      <div>
                        <span className="text-xs text-muted-foreground uppercase font-bold">Diet</span>
                        <p>{p.diet}</p>
                      </div>
                      <div>
                        <span className="text-xs text-muted-foreground uppercase font-bold">Lifestyle</span>
                        <p>{p.lifestyle}</p>
                      </div>
                    </div>
                  </div>
                ))}

                {selectedFeature.id === 'pcos' && (
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div className="p-6 rounded-2xl bg-secondary/20 border border-border/50">
                      <h4 className="font-bold mb-4 flex items-center gap-2">
                        <Leaf className="w-4 h-4 text-herbal" /> Sacred Herbs
                      </h4>
                      <ul className="space-y-3">
                        {selectedFeature.content.herbs?.map((h: string) => (
                          <li key={h} className="flex items-center gap-2 text-sm">
                            <CheckCircle2 className="w-4 h-4 text-herbal" /> {h}
                          </li>
                        ))}
                      </ul>
                    </div>
                    <div className="p-6 rounded-2xl bg-secondary/20 border border-border/50">
                      <h4 className="font-bold mb-4 flex items-center gap-2">
                        <Activity className="w-4 h-4 text-primary" /> Daily Rituals
                      </h4>
                      <ul className="space-y-3">
                        {selectedFeature.content.lifestyle?.map((l: string) => (
                          <li key={l} className="flex items-center gap-2 text-sm">
                            <CheckCircle2 className="w-4 h-4 text-primary" /> {l}
                          </li>
                        ))}
                      </ul>
                    </div>
                  </div>
                )}

                {selectedFeature.id === 'pregnancy' && selectedFeature.content.trimesters?.map((t: any) => (
                  <div key={t.name} className="p-5 rounded-2xl bg-secondary/20 border border-border/50 flex justify-between items-center">
                    <div>
                      <h4 className="font-bold text-primary">{t.name}</h4>
                      <p className="text-sm text-muted-foreground">{t.focus}</p>
                    </div>
                    <div className="text-right">
                      <span className="text-xs text-muted-foreground uppercase font-bold">Key Remedy</span>
                      <p className="font-medium">{t.key}</p>
                    </div>
                  </div>
                ))}

                {selectedFeature.id === 'menopause' && (
                  <div className="p-6 rounded-2xl bg-secondary/20 border border-border/50">
                    <p className="text-muted-foreground mb-4">Focus: <span className="text-foreground font-bold">{selectedFeature.content.focus}</span></p>
                    <div className="grid grid-cols-1 gap-3">
                      {selectedFeature.content.tips?.map((tip: string) => (
                        <div key={tip} className="flex items-center gap-3 p-3 rounded-xl bg-background/50 border border-border/30">
                          <div className="w-2 h-2 rounded-full bg-sacred-gold shadow-[0_0_8px_rgba(255,215,0,0.5)]" />
                          <span className="text-sm">{tip}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>
          </div>

          <div className="space-y-6">
            <div className="glass-card p-6 rounded-3xl">
              <h3 className="font-bold mb-4 flex items-center gap-2">
                <Info className="w-4 h-4" /> Why Ayurveda?
              </h3>
              <p className="text-sm text-muted-foreground leading-relaxed">
                Ayurveda views women's health as a reflection of the lunar cycle and natural rhythms. By balancing the Doshas during life's transitions, we can achieve hormone harmony naturally.
              </p>
            </div>

            <div className="p-6 rounded-3xl bg-primary/5 border border-primary/10">
              <h4 className="font-bold text-primary mb-2">Track Your Progress</h4>
              <p className="text-xs text-muted-foreground mb-4">Start your daily logging to see how these protocols affect your wellness.</p>
              <button
                onClick={() => navigate('/wellness')}
                className="w-full py-3 rounded-xl bg-primary text-white text-sm font-bold shadow-lg"
              >
                Go to Tracker
              </button>
            </div>
          </div>
        </div>
      </motion.div>
    );
  }

  return (
    <div className="w-full space-y-8">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="font-display text-3xl text-foreground">Devi Arogya</h1>
          <p className="text-muted-foreground">देवी आरोग्य — Women's Wellness Suite</p>
        </div>
      </div>

      <div className="space-y-8">
        {/* Hero */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="glass-card p-10 rounded-3xl text-center overflow-hidden relative flex flex-col items-center justify-center min-h-[300px]"
        >
          <div className="absolute inset-0 bg-gradient-to-br from-lotus/20 to-saffron-light/20" />
          <motion.div
            animate={{ scale: [1, 1.1, 1] }}
            transition={{ duration: 3, repeat: Infinity }}
            className="relative z-10 text-6xl mb-6"
          >
            🌸
          </motion.div>
          <h2 className="font-display text-4xl text-foreground mb-4 relative z-10">
            Embrace Your Sacred Cycle
          </h2>
          <p className="text-muted-foreground font-sacred italic text-xl relative z-10 max-w-2xl">
            Ayurvedic wisdom for every phase of womanhood
          </p>
        </motion.div>

        {/* Features Grid */}
        <div>
          <h3 className="font-display text-xl text-foreground mb-6">Wellness Modules</h3>
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.2 }}
            className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6"
          >
            {features.map((feature, i) => (
              <motion.button
                key={feature.id}
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ delay: 0.3 + i * 0.1 }}
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
                onClick={() => setActiveFeature(feature.id)}
                className="glass-card-hover p-6 rounded-2xl text-left h-full flex flex-col"
              >
                <div className={`w-14 h-14 rounded-2xl bg-gradient-to-br ${feature.color} flex items-center justify-center mb-6 shadow-lg`}>
                  <feature.icon className="w-7 h-7 text-white" />
                </div>
                <h4 className="font-display text-lg text-foreground mb-2">{feature.label}</h4>
                <p className="text-sm text-muted-foreground leading-relaxed">{feature.desc}</p>
                <div className="mt-auto pt-4 flex items-center text-xs font-bold text-primary">
                  EXPLORE <ChevronRight className="ml-1 w-3 h-3" />
                </div>
              </motion.button>
            ))}
          </motion.div>
        </div>

        {/* Privacy Badge */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
          className="flex items-center justify-center gap-2 text-herbal py-6 bg-herbal/5 rounded-2xl"
        >
          <Shield className="w-5 h-5" />
          <span className="text-base font-medium">All sensitive health data is stored locally & encrypted</span>
        </motion.div>
      </div>
    </div>
  );
};

export default WomensWellness;


