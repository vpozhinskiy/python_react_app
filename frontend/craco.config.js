module.exports = {
  webpack: {
    configure: (webpackConfig) => {
      // Disable minification
      webpackConfig.optimization.minimize = false;
      return webpackConfig;
    },
  },
};
