import { useState, useContext } from 'react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import { AuthContext } from '@/App';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { toast } from 'sonner';
import { ChefHat, User as UserIcon } from 'lucide-react';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const Profile = () => {
  const navigate = useNavigate();
  const { user } = useContext(AuthContext);
  const [address, setAddress] = useState(user?.address || '');
  const [loading, setLoading] = useState(false);

  const handleUpdateAddress = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      await axios.put(`${API}/user/address`, { address });
      toast.success('Address updated successfully!');
    } catch (error) {
      toast.error('Failed to update address');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-orange-50 via-amber-50 to-yellow-50">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-md border-b border-orange-100 py-4 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto flex items-center justify-between">
          <div className="flex items-center gap-2 cursor-pointer" onClick={() => navigate('/')}>
            <ChefHat className="w-8 h-8 text-orange-600" />
            <span className="text-2xl font-bold text-orange-600" style={{fontFamily: 'Playfair Display, serif'}}>FoodEase</span>
          </div>
          <Button variant="ghost" onClick={() => navigate('/menu')} data-testid="profile-back-menu-btn">Back to Menu</Button>
        </div>
      </header>

      <div className="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <h1 className="text-4xl font-bold text-gray-900 mb-8 flex items-center gap-3" style={{fontFamily: 'Playfair Display, serif'}}>
          <UserIcon className="w-10 h-10 text-orange-600" />
          My Profile
        </h1>

        <div className="space-y-6">
          {/* User Info */}
          <Card className="border-orange-100">
            <CardHeader>
              <CardTitle>Account Information</CardTitle>
              <CardDescription>Your personal details</CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div>
                <Label>Name</Label>
                <p className="mt-1 text-lg font-medium" data-testid="profile-name">{user?.name}</p>
              </div>
              <div>
                <Label>Email</Label>
                <p className="mt-1 text-lg font-medium" data-testid="profile-email">{user?.email}</p>
              </div>
              <div>
                <Label>Phone</Label>
                <p className="mt-1 text-lg font-medium" data-testid="profile-phone">{user?.phone}</p>
              </div>
            </CardContent>
          </Card>

          {/* Update Address */}
          <Card className="border-orange-100">
            <CardHeader>
              <CardTitle>Delivery Address</CardTitle>
              <CardDescription>Update your default delivery address</CardDescription>
            </CardHeader>
            <CardContent>
              <form onSubmit={handleUpdateAddress} className="space-y-4">
                <div>
                  <Label htmlFor="address">Address</Label>
                  <Input
                    id="address"
                    data-testid="profile-address-input"
                    type="text"
                    placeholder="123 Main St, City, State, ZIP"
                    value={address}
                    onChange={(e) => setAddress(e.target.value)}
                  />
                </div>
                <Button 
                  type="submit" 
                  className="bg-orange-600 hover:bg-orange-700"
                  disabled={loading}
                  data-testid="update-address-btn"
                >
                  {loading ? 'Updating...' : 'Update Address'}
                </Button>
              </form>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
};

export default Profile;
