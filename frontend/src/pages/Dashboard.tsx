import React, { useState, useEffect } from 'react';
import {
  Container,
  Typography,
  Grid,
  Card,
  CardContent,
  CardActions,
  Button,
  TextField,
  Box,
  Chip,
  Alert,
  CircularProgress,
  InputAdornment,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Paper,
} from '@mui/material';
import {
  Search,
  ShoppingCart,
  Category,
} from '@mui/icons-material';
import { Sweet, SweetSearch } from '../types';
import { sweetsAPI } from '../services/api';

const Dashboard: React.FC = () => {
  const [sweets, setSweets] = useState<Sweet[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string>('');
  const [searchParams, setSearchParams] = useState<SweetSearch>({});
  const [searchTerm, setSearchTerm] = useState('');

  useEffect(() => {
    loadSweets();
  }, []);

  const loadSweets = async () => {
    try {
      setLoading(true);
      const data = await sweetsAPI.getAllSweets();
      setSweets(data);
    } catch (err: any) {
      setError('Failed to load sweets');
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = async () => {
    try {
      setLoading(true);
      const searchData = { ...searchParams };
      if (searchTerm.trim()) {
        searchData.name = searchTerm.trim();
      }
      const data = await sweetsAPI.searchSweets(searchData);
      setSweets(data);
    } catch (err: any) {
      setError('Search failed');
    } finally {
      setLoading(false);
    }
  };

  const handlePurchase = async (sweetId: string, quantity: number = 1) => {
    try {
      await sweetsAPI.purchaseSweet(sweetId, quantity);
      loadSweets(); // Refresh the list
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Purchase failed');
    }
  };

  const handleSearchChange = (field: keyof SweetSearch, value: any) => {
    setSearchParams(prev => ({
      ...prev,
      [field]: value
    }));
  };

  const clearSearch = () => {
    setSearchParams({});
    setSearchTerm('');
    loadSweets();
  };

  const categories = Array.from(new Set(sweets.map(sweet => sweet.category)));

  if (loading && sweets.length === 0) {
    return (
      <Container maxWidth="lg" sx={{ mt: 4 }}>
        <Box display="flex" justifyContent="center" alignItems="center" minHeight="50vh">
          <CircularProgress />
        </Box>
      </Container>
    );
  }

  return (
    <Container maxWidth="lg" sx={{ mt: 4 }}>
      <Typography variant="h4" gutterBottom>
        Sweet Shop
      </Typography>

      {error && (
        <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError('')}>
          {error}
        </Alert>
      )}

      {/* Search Section */}
      <Paper sx={{ p: 3, mb: 3 }}>
        <Typography variant="h6" gutterBottom>
          Search & Filter
        </Typography>
        <Grid container spacing={2} alignItems="center">
          <Grid size={{ xs: 12, md: 4 }}>
            <TextField
              fullWidth
              label="Search by name"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              InputProps={{
                startAdornment: (
                  <InputAdornment position="start">
                    <Search />
                  </InputAdornment>
                ),
              }}
            />
          </Grid>
          <Grid size={{ xs: 12, md: 3 }}>
            <FormControl fullWidth>
              <InputLabel>Category</InputLabel>
              <Select
                value={searchParams.category || ''}
                onChange={(e) => handleSearchChange('category', e.target.value || undefined)}
                label="Category"
              >
                <MenuItem value="">All Categories</MenuItem>
                {categories.map(category => (
                  <MenuItem key={category} value={category}>
                    {category}
                  </MenuItem>
                ))}
              </Select>
            </FormControl>
          </Grid>
          <Grid size={{ xs: 12, md: 2 }}>
            <TextField
              fullWidth
              label="Min Price"
              type="number"
              value={searchParams.min_price || ''}
              onChange={(e) => handleSearchChange('min_price', e.target.value ? parseFloat(e.target.value) : undefined)}
            />
          </Grid>
          <Grid size={{ xs: 12, md: 2 }}>
            <TextField
              fullWidth
              label="Max Price"
              type="number"
              value={searchParams.max_price || ''}
              onChange={(e) => handleSearchChange('max_price', e.target.value ? parseFloat(e.target.value) : undefined)}
            />
          </Grid>
          <Grid size={{ xs: 12, md: 1 }}>
            <Button
              variant="contained"
              onClick={handleSearch}
              disabled={loading}
              fullWidth
            >
              Search
            </Button>
          </Grid>
        </Grid>
        <Box sx={{ mt: 2 }}>
          <Button variant="outlined" onClick={clearSearch}>
            Clear Filters
          </Button>
        </Box>
      </Paper>

      {/* Sweets Grid */}
      <Grid container spacing={3}>
        {sweets.map((sweet) => (
          <Grid size={{ xs: 12, sm: 6, md: 4 }} key={sweet.id}>
            <Card sx={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
              <CardContent sx={{ flexGrow: 1 }}>
                <Typography variant="h6" component="h2" gutterBottom>
                  {sweet.name}
                </Typography>
                <Box sx={{ mb: 2 }}>
                  <Chip
                    icon={<Category />}
                    label={sweet.category}
                    color="primary"
                    size="small"
                    sx={{ mr: 1 }}
                  />
                  <Chip
                    label={`$${sweet.price.toFixed(2)}`}
                    color="secondary"
                    size="small"
                  />
                </Box>
                {sweet.description && (
                  <Typography variant="body2" color="text.secondary" paragraph>
                    {sweet.description}
                  </Typography>
                )}
                <Typography variant="h6" color={sweet.quantity > 0 ? 'success.main' : 'error.main'}>
                  Stock: {sweet.quantity}
                </Typography>
              </CardContent>
              <CardActions>
                <Button
                  variant="contained"
                  startIcon={<ShoppingCart />}
                  disabled={sweet.quantity === 0}
                  onClick={() => handlePurchase(sweet.id)}
                  fullWidth
                >
                  {sweet.quantity === 0 ? 'Out of Stock' : 'Purchase'}
                </Button>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>

      {sweets.length === 0 && !loading && (
        <Box textAlign="center" sx={{ mt: 4 }}>
          <Typography variant="h6" color="text.secondary">
            No sweets found
          </Typography>
        </Box>
      )}
    </Container>
  );
};

export default Dashboard;
