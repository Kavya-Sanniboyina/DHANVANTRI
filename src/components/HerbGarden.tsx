import { useState, useMemo } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  ArrowLeft,
  Leaf,
  Search,
  Camera,
  Info,
  X,
  CheckCircle,
  Sparkles,
  ExternalLink,
  ChevronRight
} from 'lucide-react';
import { useNavigate } from 'react-router-dom';

const herbs = [
  {
    id: 'tulsi',
    name: 'Tulsi',
    sanskrit: 'तुलसी',
    benefit: 'Immunity & Respiratory',
    emoji: '🌿',
    description: 'Known as the "Queen of Herbs", Tulsi is a potent adaptogen that helps the body cope with stress and boosts immunity.',
    uses: ['Steam inhalation for cold', 'Tea for stress relief', 'Chewing leaves for oral health']
  },
  {
    id: 'ashwa',
    name: 'Ashwagandha',
    sanskrit: 'अश्वगंधा',
    benefit: 'Stress & Vitality',
    emoji: '🌱',
    description: 'One of the most important herbs in Ayurveda, used for millennia to relieve stress, increase energy levels, and improve concentration.',
    uses: ['Powder with warm milk at night', 'Capsules for general vitality', 'Roots in decoctions']
  },
  {
    id: 'turmeric',
    name: 'Turmeric',
    sanskrit: 'हरिद्रा',
    benefit: 'Anti-inflammatory',
    emoji: '🧡',
    description: 'A powerful antioxidant with anti-inflammatory properties. Contains curcumin which supports joint health and skin glow.',
    uses: ['Golden milk (Haldi Doodh)', 'External application for wounds', 'Cooking for daily immunity']
  },
  {
    id: 'brahmi',
    name: 'Brahmi',
    sanskrit: 'ब्राह्मी',
    benefit: 'Memory & Focus',
    emoji: '🧠',
    description: 'The premier herb for the brain and nervous system. It enhances memory, cognitive function, and promotes mental clarity.',
    uses: ['Brahmi Ghee', 'Oil for head massage', 'Supplement for students and elderly']
  },
  {
    id: 'neem',
    name: 'Neem',
    sanskrit: 'निम्ब',
    benefit: 'Skin & Detox',
    emoji: '🍃',
    description: 'The ultimate blood purifier. Highly antibacterial and antifungal, it is excellent for skin conditions and detoxifying the liver.',
    uses: ['Face packs for acne', 'Water for bathing', 'Twigs for dental care']
  },
  {
    id: 'amla',
    name: 'Amla',
    sanskrit: 'आमलकी',
    benefit: 'Vitamin C & Hair',
    emoji: '🫒',
    description: 'A rich source of Vitamin C. It supports digestive health, strengthens hair, and acts as a powerful rejuvenator (Rasayana).',
    uses: ['Chyawanprash', 'Hair oiling', 'Fresh juice for digestion']
  },
  {
    id: 'shatavari',
    name: 'Shatavari',
    sanskrit: 'शतावरी',
    benefit: 'Female Hormones',
    emoji: '🥛',
    description: 'The main Ayurvedic rejuvenative for women. It balances hormones, supports reproductive health, and provides cooling relief.',
    uses: ['Nourishing tonic', 'Powder with milk', 'Shatavari Ghee']
  },
  {
    id: 'triphala',
    name: 'Triphala',
    sanskrit: 'त्रिफला',
    benefit: 'Digestion & Detox',
    emoji: '🫐',
    description: 'A combination of three fruits (Amalaki, Bibhitaki, Haritaki). It is the most popular formula for gentle detoxification and regular digestion.',
    uses: ['Internal detox at night', 'Eye wash when diluted', 'General health tonic']
  }
];

const HerbGarden = () => {
  const navigate = useNavigate();
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedHerb, setSelectedHerb] = useState<typeof herbs[0] | null>(null);
  const [isIdentifyMode, setIsIdentifyMode] = useState(false);
  const [isIdentifying, setIsIdentifying] = useState(false);
  const [identifiedResult, setIdentifiedResult] = useState<typeof herbs[0] | null>(null);

  const filteredHerbs = useMemo(() => {
    return herbs.filter(h =>
      h.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
      h.benefit.toLowerCase().includes(searchQuery.toLowerCase()) ||
      h.sanskrit.includes(searchQuery)
    );
  }, [searchQuery]);

  const startIdentification = () => {
    setIsIdentifyMode(true);
    setIsIdentifying(true);
    // Simulate identification
    setTimeout(() => {
      setIsIdentifying(false);
      setIdentifiedResult(herbs[0]); // Simulating Tulsi detection
    }, 3000);
  };

  return (
    <div className="w-full space-y-8 flex-1 min-h-0 overflow-y-auto pb-10">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="font-display text-3xl text-foreground">Herb Garden</h1>
          <p className="text-muted-foreground">Interactive exploration of Ayurvedic sacred plants</p>
        </div>
      </div>

      <AnimatePresence mode="wait">
        {isIdentifyMode ? (
          <motion.div
            key="id-mode"
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.95 }}
            className="glass-card p-8 rounded-3xl min-h-[500px] flex flex-col items-center justify-center relative overflow-hidden"
          >
            <button
              onClick={() => { setIsIdentifyMode(false); setIdentifiedResult(null); }}
              className="absolute top-6 right-6 p-2 rounded-full hover:bg-secondary/50 transition-colors z-20"
            >
              <X className="w-6 h-6" />
            </button>

            {!identifiedResult ? (
              <div className="text-center space-y-8">
                <div className="relative w-64 h-64 mx-auto">
                  <div className="absolute inset-0 rounded-full border-4 border-dashed border-primary/30 animate-spin-slow" />
                  <div className="absolute inset-4 rounded-full bg-primary/10 flex items-center justify-center">
                    <Camera className="w-20 h-20 text-primary opacity-50" />
                  </div>
                  {isIdentifying && (
                    <motion.div
                      className="absolute left-0 right-0 h-1 bg-primary/80 blur-sm shadow-[0_0_15px_rgba(var(--primary),0.5)]"
                      animate={{ top: ['10%', '90%', '10%'] }}
                      transition={{ duration: 2, repeat: Infinity }}
                    />
                  )}
                </div>
                <div>
                  <h3 className="text-2xl font-display mb-2">Analyzing Herb Characteristics...</h3>
                  <p className="text-muted-foreground">Using visual biomarkers to identify the sacred plant</p>
                </div>
              </div>
            ) : (
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                className="text-center space-y-6 max-w-md"
              >
                <div className="w-32 h-32 rounded-3xl bg-herbal/20 flex items-center justify-center text-6xl mx-auto shadow-xl">
                  {identifiedResult.emoji}
                </div>
                <div>
                  <div className="flex items-center justify-center gap-2 text-herbal mb-1">
                    <CheckCircle className="w-5 h-5" />
                    <span className="font-bold tracking-widest text-xs uppercase">Identification Successful</span>
                  </div>
                  <h2 className="text-4xl font-display text-foreground">{identifiedResult.name}</h2>
                  <p className="font-sacred text-herbal text-xl">{identifiedResult.sanskrit}</p>
                </div>
                <p className="text-muted-foreground leading-relaxed">
                  {identifiedResult.description}
                </p>
                <button
                  onClick={() => { setSelectedHerb(identifiedResult); setIsIdentifyMode(false); setIdentifiedResult(null); }}
                  className="btn-sacred w-full py-4 text-lg"
                >
                  View Details
                </button>
              </motion.div>
            )}
          </motion.div>
        ) : (
          <div className="space-y-8">
            {/* Search & Action Bar */}
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              className="flex flex-col md:row gap-4"
            >
              <div className="flex flex-col md:flex-row gap-4 w-full">
                <div className="flex-1 glass-card rounded-2xl flex items-center gap-4 px-6 py-1 border-border/50 focus-within:border-primary/50 transition-colors">
                  <Search className="w-5 h-5 text-muted-foreground" />
                  <input
                    type="text"
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    placeholder="Search by name, benefit, or sanskrit..."
                    className="flex-1 py-4 bg-transparent border-none outline-none text-foreground placeholder:text-muted-foreground/50"
                  />
                  {searchQuery && (
                    <button onClick={() => setSearchQuery('')} className="p-1 hover:bg-secondary rounded-full">
                      <X className="w-4 h-4" />
                    </button>
                  )}
                </div>
                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  onClick={startIdentification}
                  className="btn-sacred px-8 py-4 flex items-center justify-center gap-3 shadow-lg"
                >
                  <Camera className="w-5 h-5" />
                  <span className="font-bold">AR Identify</span>
                </motion.button>
              </div>
            </motion.div>

            {/* Herb Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
              <AnimatePresence>
                {filteredHerbs.map((herb, i) => (
                  <motion.button
                    layout
                    key={herb.id}
                    initial={{ opacity: 0, scale: 0.9 }}
                    animate={{ opacity: 1, scale: 1 }}
                    exit={{ opacity: 0, scale: 0.9 }}
                    transition={{ delay: i * 0.05 }}
                    whileHover={{ scale: 1.02, y: -5 }}
                    onClick={() => setSelectedHerb(herb)}
                    className={`glass-card-hover p-6 rounded-3xl text-left flex flex-col h-full border-border/40 ${selectedHerb?.id === herb.id ? 'border-primary ring-2 ring-primary/20 bg-primary/5' : ''}`}
                  >
                    <div className="flex items-start justify-between mb-4">
                      <div className="w-14 h-14 rounded-2xl bg-secondary/30 flex items-center justify-center text-3xl shadow-inner">
                        {herb.emoji}
                      </div>
                      <div className="text-xs font-sacred text-herbal bg-herbal/10 px-2.5 py-1 rounded-full border border-herbal/20">
                        {herb.sanskrit}
                      </div>
                    </div>
                    <h3 className="text-xl font-bold text-foreground mb-1">{herb.name}</h3>
                    <p className="text-xs font-medium text-primary uppercase tracking-wider mb-3">{herb.benefit}</p>
                    <p className="text-sm text-muted-foreground line-clamp-2 leading-relaxed mb-4">
                      {herb.description}
                    </p>
                    <div className="mt-auto flex items-center text-primary text-xs font-bold pt-4 border-t border-border/30">
                      VIEW DETAILS <ChevronRight className="w-3 h-3 ml-1" />
                    </div>
                  </motion.button>
                ))}
              </AnimatePresence>
            </div>

            {/* Empty State */}
            {filteredHerbs.length === 0 && (
              <div className="text-center py-20 glass-card rounded-3xl">
                <Leaf className="w-12 h-12 text-muted-foreground/30 mx-auto mb-4" />
                <h3 className="text-xl font-display text-muted-foreground">No herbs found matching your search</h3>
                <button onClick={() => setSearchQuery('')} className="mt-4 text-primary font-bold hover:underline">Clear Search</button>
              </div>
            )}
          </div>
        )}
      </AnimatePresence>

      {/* Detail Modal */}
      <AnimatePresence>
        {selectedHerb && (
          <div className="fixed inset-0 z-[60] flex items-center justify-center p-4">
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              onClick={() => setSelectedHerb(null)}
              className="absolute inset-0 bg-black/60 backdrop-blur-sm"
            />
            <motion.div
              initial={{ scale: 0.9, opacity: 0, y: 20 }}
              animate={{ scale: 1, opacity: 1, y: 0 }}
              exit={{ scale: 0.9, opacity: 0, y: 20 }}
              className="relative bg-background w-full max-w-2xl rounded-[2.5rem] shadow-2xl overflow-hidden flex flex-col max-h-[90vh]"
            >
              <div className="absolute top-6 right-6 z-10">
                <button
                  onClick={() => setSelectedHerb(null)}
                  className="p-2 rounded-full bg-black/5 hover:bg-black/10 transition-colors"
                >
                  <X className="w-6 h-6" />
                </button>
              </div>

              <div className="flex-1 overflow-y-auto">
                <div className="h-64 bg-gradient-to-br from-herbal/30 to-sacred-gold/20 relative flex items-center justify-center">
                  <span className="text-9xl filter drop-shadow-2xl">{selectedHerb.emoji}</span>
                  <div className="absolute bottom-0 left-0 right-0 p-8 pt-20 bg-gradient-to-t from-background to-transparent">
                    <div className="flex items-center justify-between">
                      <div>
                        <h2 className="text-4xl font-display text-foreground">{selectedHerb.name}</h2>
                        <p className="font-sacred text-herbal text-2xl">{selectedHerb.sanskrit}</p>
                      </div>
                      <div className="text-right">
                        <span className="text-xs font-bold text-primary uppercase tracking-widest">{selectedHerb.benefit}</span>
                      </div>
                    </div>
                  </div>
                </div>

                <div className="p-8 space-y-8">
                  <div className="space-y-4">
                    <h4 className="flex items-center gap-2 font-display text-xl">
                      <Info className="w-5 h-5 text-primary" /> About this plant
                    </h4>
                    <p className="text-muted-foreground leading-relaxed text-lg">
                      {selectedHerb.description}
                    </p>
                  </div>

                  <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div className="space-y-4">
                      <h4 className="font-bold flex items-center gap-2">
                        <CheckCircle className="w-5 h-5 text-herbal" /> Common Uses
                      </h4>
                      <ul className="space-y-3">
                        {selectedHerb.uses.map((use, i) => (
                          <li key={i} className="text-sm bg-secondary/30 p-3 rounded-xl border border-border/40">
                            {use}
                          </li>
                        ))}
                      </ul>
                    </div>
                    <div className="p-6 rounded-3xl bg-primary/5 border border-primary/10 flex flex-col justify-center text-center space-y-4">
                      <Sparkles className="w-10 h-10 text-sacred-gold mx-auto" />
                      <p className="text-sm italic text-muted-foreground">"Herbs are the concentrated essence of sunlight and earthly minerals, crafted by nature for our healing."</p>
                      <button className="text-primary font-bold text-xs flex items-center justify-center gap-1 hover:underline">
                        LEARN MORE IN DHANVANTARI AI <ExternalLink className="w-3 h-3" />
                      </button>
                    </div>
                  </div>
                </div>
              </div>

              <div className="px-8 py-6 border-t border-border bg-secondary/5">
                <button
                  onClick={() => setSelectedHerb(null)}
                  className="w-full py-4 rounded-2xl bg-foreground text-background font-bold hover:opacity-90 transition-opacity"
                >
                  Close Garden Guide
                </button>
              </div>
            </motion.div>
          </div>
        )}
      </AnimatePresence>
    </div>
  );
};

export default HerbGarden;

