import { LucideIcon } from 'lucide-react';
import { ImageWithFallback } from './figma/ImageWithFallback';

interface InfoSectionProps {
  title: string;
  description: string;
  image: string;
  icon: LucideIcon;
  imagePosition: 'left' | 'right';
  stats: { value: string; label: string }[];
}

export function InfoSection({ 
  title, 
  description, 
  image, 
  icon: Icon, 
  imagePosition,
  stats 
}: InfoSectionProps) {
  return (
    <section className="py-20 px-6">
      <div className="max-w-7xl mx-auto">
        <div className={`grid lg:grid-cols-2 gap-12 items-center ${
          imagePosition === 'left' ? 'lg:grid-flow-dense' : ''
        }`}>
          {/* Content */}
          <div className={imagePosition === 'left' ? 'lg:col-start-2' : ''}>
            <div className="inline-flex items-center justify-center w-14 h-14 bg-[#17a2b8]/10 rounded-xl mb-6">
              <Icon className="w-7 h-7 text-[#17a2b8]" />
            </div>
            
            <h2 className="mb-4 text-slate-900">{title}</h2>
            <p className="text-slate-600 mb-8">
              {description}
            </p>
            
            {/* Stats */}
            <div className="grid grid-cols-3 gap-6">
              {stats.map((stat, index) => (
                <div key={index} className="text-center lg:text-left">
                  <div className="text-[#17a2b8] mb-1">{stat.value}</div>
                  <div className="text-slate-600">{stat.label}</div>
                </div>
              ))}
            </div>
            
            <button className="mt-8 px-6 py-3 bg-[#17a2b8] text-white rounded-lg hover:bg-[#138496] transition-colors shadow-sm">
              Learn More
            </button>
          </div>
          
          {/* Image */}
          <div className={imagePosition === 'left' ? 'lg:col-start-1 lg:row-start-1' : ''}>
            <div className="relative rounded-2xl overflow-hidden shadow-2xl">
              <ImageWithFallback 
                src={image} 
                alt={title}
                className="w-full h-[400px] object-cover"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-black/20 to-transparent"></div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}