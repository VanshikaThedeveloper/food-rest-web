import { useContext } from 'react';
import { useNavigate } from 'react-router-dom';
import { AuthContext } from '@/App';
import { Button } from '@/components/ui/button';
import { ShoppingCart, User, LogOut, ChefHat, Clock, Truck } from 'lucide-react';

const Home = () => {
  const navigate = useNavigate();
  const { user, logout } = useContext(AuthContext);

  return (
    <div className="min-h-screen bg-gradient-to-br from-orange-50 via-amber-50 to-yellow-50">
      {/* Header */}
      <header className="fixed top-0 left-0 right-0 z-50 bg-white/80 backdrop-blur-md border-b border-orange-100">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between">
          <div className="flex items-center gap-2 cursor-pointer" onClick={() => navigate('/')}>
            <ChefHat className="w-8 h-8 text-orange-600" />
            <span className="text-2xl font-bold text-orange-600" style={{fontFamily: 'Playfair Display, serif'}}>FoodEase</span>
          </div>
          <nav className="hidden md:flex items-center gap-6">
            <Button variant="ghost" onClick={() => navigate('/menu')} data-testid="nav-menu-btn">Menu</Button>
            {user ? (
              <>
                <Button variant="ghost" onClick={() => navigate('/orders')} data-testid="nav-orders-btn">Orders</Button>
                <Button variant="ghost" onClick={() => navigate('/cart')} data-testid="nav-cart-btn">
                  <ShoppingCart className="w-4 h-4 mr-2" />
                  Cart
                </Button>
                <Button variant="ghost" onClick={() => navigate('/profile')} data-testid="nav-profile-btn">
                  <User className="w-4 h-4 mr-2" />
                  Profile
                </Button>
                <Button variant="ghost" onClick={logout} data-testid="nav-logout-btn">
                  <LogOut className="w-4 h-4 mr-2" />
                  Logout
                </Button>
              </>
            ) : (
              <Button onClick={() => navigate('/auth')} className="bg-orange-600 hover:bg-orange-700" data-testid="nav-login-btn">
                Login
              </Button>
            )}
          </nav>
        </div>
      </header>

      {/* Hero Section */}
      <section className="pt-32 pb-20 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <div className="grid md:grid-cols-2 gap-12 items-center">
            <div>
              <h1 className="text-5xl sm:text-6xl lg:text-7xl font-bold text-gray-900 mb-6 leading-tight" style={{fontFamily: 'Playfair Display, serif'}}>
                Delicious Food,<br />
                <span className="text-orange-600">Delivered Fast</span>
              </h1>
              <p className="text-lg sm:text-xl text-gray-600 mb-8">
                Order your favorite meals from our curated menu and enjoy fast, reliable delivery right to your doorstep.
              </p>
              <div className="flex gap-4">
                <Button 
                  size="lg" 
                  className="bg-orange-600 hover:bg-orange-700 text-lg px-8 py-6 rounded-full"
                  onClick={() => navigate('/menu')}
                  data-testid="hero-order-now-btn"
                >
                  Order Now
                </Button>
                <Button 
                  size="lg" 
                  variant="outline" 
                  className="text-lg px-8 py-6 rounded-full border-orange-600 text-orange-600 hover:bg-orange-50"
                  onClick={() => navigate('/menu')}
                  data-testid="hero-view-menu-btn"
                >
                  View Menu
                </Button>
              </div>
            </div>
            <div className="relative">
              <div className="absolute inset-0 bg-gradient-to-br from-orange-400 to-amber-400 rounded-3xl rotate-6 opacity-20"></div>
              <img 
                src="https://images.unsplash.com/photo-1600891964599-f61ba0e24092?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NjZ8MHwxfHNlYXJjaHwxfHxyZXN0YXVyYW50JTIwZm9vZHxlbnwwfHx8fDE3NjA2MzY4MjN8MA&ixlib=rb-4.1.0&q=85"
                alt="Delicious food"
                className="relative rounded-3xl shadow-2xl w-full h-auto object-cover"
              />
            </div>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="py-20 px-4 sm:px-6 lg:px-8 bg-white">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-4xl font-bold text-center text-gray-900 mb-16" style={{fontFamily: 'Playfair Display, serif'}}>
            Why Choose FoodEase?
          </h2>
          <div className="grid md:grid-cols-3 gap-8">
            <div className="text-center p-8 rounded-2xl bg-gradient-to-br from-orange-50 to-amber-50 hover:shadow-lg transition-shadow" data-testid="feature-quality">
              <div className="w-16 h-16 bg-orange-600 rounded-full flex items-center justify-center mx-auto mb-4">
                <ChefHat className="w-8 h-8 text-white" />
              </div>
              <h3 className="text-xl font-bold text-gray-900 mb-3">Quality Food</h3>
              <p className="text-gray-600">Fresh ingredients and expert chefs crafting delicious meals every day.</p>
            </div>
            <div className="text-center p-8 rounded-2xl bg-gradient-to-br from-orange-50 to-amber-50 hover:shadow-lg transition-shadow" data-testid="feature-delivery">
              <div className="w-16 h-16 bg-orange-600 rounded-full flex items-center justify-center mx-auto mb-4">
                <Truck className="w-8 h-8 text-white" />
              </div>
              <h3 className="text-xl font-bold text-gray-900 mb-3">Fast Delivery</h3>
              <p className="text-gray-600">Get your food delivered hot and fresh within 30-45 minutes.</p>
            </div>
            <div className="text-center p-8 rounded-2xl bg-gradient-to-br from-orange-50 to-amber-50 hover:shadow-lg transition-shadow" data-testid="feature-service">
              <div className="w-16 h-16 bg-orange-600 rounded-full flex items-center justify-center mx-auto mb-4">
                <Clock className="w-8 h-8 text-white" />
              </div>
              <h3 className="text-xl font-bold text-gray-900 mb-3">24/7 Service</h3>
              <p className="text-gray-600">Order anytime, anywhere. We're always here to serve you.</p>
            </div>
          </div>
        </div>
      </section>

      {/* Special Offers */}
      <section className="py-20 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <div className="bg-gradient-to-r from-orange-600 to-amber-600 rounded-3xl p-12 text-white text-center shadow-2xl">
            <h2 className="text-4xl font-bold mb-4" style={{fontFamily: 'Playfair Display, serif'}}>Special Offer!</h2>
            <p className="text-xl mb-6">Get 20% off on your first order. Free delivery on orders above $25!</p>
            <Button 
              size="lg" 
              className="bg-white text-orange-600 hover:bg-gray-100 text-lg px-8 py-6 rounded-full"
              onClick={() => navigate('/menu')}
              data-testid="offer-order-btn"
            >
              Order Now & Save
            </Button>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-white py-12 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto text-center">
          <div className="flex items-center justify-center gap-2 mb-4">
            <ChefHat className="w-8 h-8 text-orange-600" />
            <span className="text-2xl font-bold" style={{fontFamily: 'Playfair Display, serif'}}>FoodEase</span>
          </div>
          <p className="text-gray-400">© 2025 FoodEase. All rights reserved.</p>
        </div>
      </footer>
    </div>
  );
};

export default Home;
