import React, { useState, useEffect } from 'react';
import {
  Container,
  Typography,
  Button,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  Grid,
  Card,
  CardContent,
  CardActions,
  IconButton,
  Box,
  Alert,
  CircularProgress,
  Chip,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
} from '@mui/material';
import {
  Add,
  Edit,
  Delete,
  Inventory,
} from '@mui/icons-material';
import { Sweet, SweetCreate, SweetUpdate } from '../types';
import { sweetsAPI } from '../services/api';

const AdminPanel: React.FC = () => {
  const [sweets, setSweets] = useState<Sweet[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string>('');
  const [openDialog, setOpenDialog] = useState(false);
  const [editingSweet, setEditingSweet] = useState<Sweet | null>(null);
  const [formData, setFormData] = useState<SweetCreate>({
    name: '',
    category: '',
    price: 0,
    quantity: 0,
    description: '',
  });
  const [restockDialog, setRestockDialog] = useState(false);
  const [restockQuantity, setRestockQuantity] = useState(0);
  const [selectedSweet, setSelectedSweet] = useState<Sweet | null>(null);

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

  const handleOpenDialog = (sweet?: Sweet) => {
    if (sweet) {
      setEditingSweet(sweet);
      setFormData({
        name: sweet.name,
        category: sweet.category,
        price: sweet.price,
        quantity: sweet.quantity,
        description: sweet.description || '',
      });
    } else {
      setEditingSweet(null);
      setFormData({
        name: '',
        category: '',
        price: 0,
        quantity: 0,
        description: '',
      });
    }
    setError(''); // Clear any previous errors
    setOpenDialog(true);
  };

  const handleCloseDialog = () => {
    setOpenDialog(false);
    setEditingSweet(null);
    setFormData({
      name: '',
      category: '',
      price: 0,
      quantity: 0,
      description: '',
    });
  };

  const handleSubmit = async () => {
    // Clear any previous errors
    setError('');
    
    // Debug: Log form data
    console.log('Form data being submitted:', formData);
    
    // Validate form data
    if (!formData.name.trim()) {
      setError('Name is required');
      return;
    }
    if (!formData.category.trim()) {
      setError('Category is required');
      return;
    }
    if (formData.price <= 0) {
      setError('Price must be greater than 0');
      return;
    }
    if (formData.quantity < 0) {
      setError('Quantity must be 0 or greater');
      return;
    }

    try {
      if (editingSweet) {
        const updateData: SweetUpdate = {
          name: formData.name.trim(),
          category: formData.category.trim(),
          price: formData.price,
          quantity: formData.quantity,
          description: formData.description?.trim() || undefined,
        };
        console.log('Updating sweet with data:', updateData);
        await sweetsAPI.updateSweet(editingSweet.id, updateData);
      } else {
        const createData = {
          name: formData.name.trim(),
          category: formData.category.trim(),
          price: formData.price,
          quantity: formData.quantity,
          description: formData.description?.trim() || undefined,
        };
        console.log('Creating sweet with data:', createData);
        await sweetsAPI.createSweet(createData);
      }
      handleCloseDialog();
      loadSweets();
    } catch (err: any) {
      console.error('Sweet operation error:', err);
      if (err.response?.data?.detail) {
        setError(err.response.data.detail);
      } else if (err.response?.data) {
        setError(JSON.stringify(err.response.data));
      } else {
        setError('Operation failed');
      }
    }
  };

  const handleDelete = async (sweetId: string) => {
    if (window.confirm('Are you sure you want to delete this sweet?')) {
      try {
        await sweetsAPI.deleteSweet(sweetId);
        loadSweets();
      } catch (err: any) {
        setError(err.response?.data?.detail || 'Delete failed');
      }
    }
  };

  const handleOpenRestock = (sweet: Sweet) => {
    setSelectedSweet(sweet);
    setRestockQuantity(0);
    setRestockDialog(true);
  };

  const handleRestock = async () => {
    if (selectedSweet && restockQuantity > 0) {
      try {
        await sweetsAPI.restockSweet(selectedSweet.id, restockQuantity);
        setRestockDialog(false);
        loadSweets();
      } catch (err: any) {
        setError(err.response?.data?.detail || 'Restock failed');
      }
    }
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
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={3}>
        <Typography variant="h4">
          Admin Panel
        </Typography>
        <Button
          variant="contained"
          startIcon={<Add />}
          onClick={() => handleOpenDialog()}
        >
          Add Sweet
        </Button>
      </Box>

      {error && (
        <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError('')}>
          {error}
        </Alert>
      )}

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
                <IconButton
                  color="primary"
                  onClick={() => handleOpenDialog(sweet)}
                >
                  <Edit />
                </IconButton>
                <IconButton
                  color="secondary"
                  onClick={() => handleOpenRestock(sweet)}
                >
                  <Inventory />
                </IconButton>
                <IconButton
                  color="error"
                  onClick={() => handleDelete(sweet.id)}
                >
                  <Delete />
                </IconButton>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Add/Edit Dialog */}
      <Dialog open={openDialog} onClose={handleCloseDialog} maxWidth="sm" fullWidth>
        <DialogTitle>
          {editingSweet ? 'Edit Sweet' : 'Add New Sweet'}
        </DialogTitle>
        <DialogContent>
          <Grid container spacing={2} sx={{ mt: 1 }}>
            <Grid size={{ xs: 12 }}>
              <TextField
                fullWidth
                label="Name"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                required
              />
            </Grid>
            <Grid size={{ xs: 12, sm: 6 }}>
              <TextField
                fullWidth
                label="Category"
                value={formData.category}
                onChange={(e) => setFormData({ ...formData, category: e.target.value })}
                required
                placeholder="Enter category name (e.g., Cakes, Cookies, Candies)"
                helperText="Enter a new category or select from existing ones below"
              />
            </Grid>
            {categories.length > 0 && (
              <Grid size={{ xs: 12 }}>
                <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>
                  Existing categories:
                </Typography>
                <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1 }}>
                  {categories.map(category => (
                    <Chip
                      key={category}
                      label={category}
                      onClick={() => setFormData({ ...formData, category })}
                      variant={formData.category === category ? "filled" : "outlined"}
                      color={formData.category === category ? "primary" : "default"}
                    />
                  ))}
                </Box>
              </Grid>
            )}
            <Grid size={{ xs: 12, sm: 6 }}>
              <TextField
                fullWidth
                label="Price"
                type="number"
                value={formData.price}
                onChange={(e) => setFormData({ ...formData, price: parseFloat(e.target.value) || 0 })}
                required
                inputProps={{ min: 0, step: 0.01 }}
              />
            </Grid>
            <Grid size={{ xs: 12, sm: 6 }}>
              <TextField
                fullWidth
                label="Quantity"
                type="number"
                value={formData.quantity}
                onChange={(e) => setFormData({ ...formData, quantity: parseInt(e.target.value) || 0 })}
                required
                inputProps={{ min: 0 }}
              />
            </Grid>
            <Grid size={{ xs: 12 }}>
              <TextField
                fullWidth
                label="Description"
                multiline
                rows={3}
                value={formData.description}
                onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              />
            </Grid>
          </Grid>
        </DialogContent>
        <DialogActions>
          <Button onClick={handleCloseDialog}>Cancel</Button>
          <Button onClick={handleSubmit} variant="contained">
            {editingSweet ? 'Update' : 'Create'}
          </Button>
        </DialogActions>
      </Dialog>

      {/* Restock Dialog */}
      <Dialog open={restockDialog} onClose={() => setRestockDialog(false)}>
        <DialogTitle>Restock Sweet</DialogTitle>
        <DialogContent>
          <Typography variant="body1" gutterBottom>
            Restock: {selectedSweet?.name}
          </Typography>
          <TextField
            fullWidth
            label="Quantity to Add"
            type="number"
            value={restockQuantity}
            onChange={(e) => setRestockQuantity(parseInt(e.target.value) || 0)}
            inputProps={{ min: 1 }}
            sx={{ mt: 2 }}
          />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setRestockDialog(false)}>Cancel</Button>
          <Button onClick={handleRestock} variant="contained" disabled={restockQuantity <= 0}>
            Restock
          </Button>
        </DialogActions>
      </Dialog>
    </Container>
  );
};

export default AdminPanel;
